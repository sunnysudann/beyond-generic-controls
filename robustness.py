"""Robustness checks for the main comparisons on the specific list (tau = 10%).

1. Cluster bootstrap: 95% confidence intervals for differences in mean specific nDCG@10,
   resampling parent techniques (with their sub-techniques) 10,000 times.
2. Training-only generic labels: the generic set is taken from each fold's training
   techniques for scoring too (not from the full mapping), so the test labels use no
   information from test techniques.
3. Other fold seeds: the systems that need no GPU (popularity, mitigation lookup, the two
   text classifiers and the lookup + classifier mix) are rebuilt and scored with four more
   fold seeds.

Usage:  python robustness.py   (after run_extra.py and run_lookup.py)
Writes: results/bootstrap_ci.csv, results/train_only_labels.csv, results/fold_seeds.csv
"""
import collections
import csv

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import per_query, rank_from_scores
from ctrlmap.runner import load_scores
from ctrlmap.two_list import qrel_views, restrict, split_sets, two_list_runs

TAU = 0.10
ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
cids = ds.cids
spec = qrel_views(ds, TAU)["specific"]
NAMES = {
    "Lookup + classifier": "Mitigation lookup + classifier (tuned mix)",
    "Mitigation lookup": "Mitigation lookup",
    "Classifier (mitigation IDs)": "Classifier: one-vs-rest logistic regression (mitigation IDs)",
    "Classifier (Q-bridge)": "Classifier: one-vs-rest logistic regression (Q-bridge)",
    "Classifier (Q-basic)": "Classifier: one-vs-rest logistic regression (Q-basic)",
    "Stacked ranker": "Stacked ranker (all text signals + prior)",
    "Stack without mitigation text": "Stacked ranker without mitigation text (Q-basic signals + prior)",
    "Popularity": "Popularity",
}


def write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def specific_ndcg(folds, scores, labels=spec):
    _, s, _ = two_list_runs(ds, folds, scores, TAU)
    return per_query(s, labels, ["ndcg@10"])["ndcg@10"]


folds13 = list(ds.grouped_folds(5, 0.2, 13))
S = {k: load_scores(f"scores/{v}.pkl") for k, v in NAMES.items()}
nd = {k: specific_ndcg(folds13, s) for k, s in S.items()}

# 1. cluster bootstrap ---------------------------------------------------------------
PAIRS = [("Lookup + classifier", "Mitigation lookup"), ("Lookup + classifier", "Classifier (Q-bridge)"),
         ("Mitigation lookup", "Classifier (Q-bridge)"), ("Mitigation lookup", "Classifier (mitigation IDs)"),
         ("Classifier (Q-bridge)", "Stacked ranker"), ("Classifier (Q-basic)", "Stack without mitigation text"),
         ("Stacked ranker", "Popularity")]
groups = collections.defaultdict(list)
for t in spec:
    groups[ds.techniques[t]["parent"]].append(t)
keys = sorted(groups)
rng = np.random.default_rng(13)
rows = []
for a, b in PAIRS:
    d = {g: [nd[a][t] - nd[b][t] for t in groups[g]] for g in keys}
    sums = np.array([sum(d[g]) for g in keys]); cnt = np.array([len(d[g]) for g in keys])
    boot = []
    for _ in range(10000):
        idx = rng.integers(0, len(keys), len(keys))
        boot.append(sums[idx].sum() / cnt[idx].sum())
    lo, hi = np.percentile(boot, [2.5, 97.5])
    rows.append({"system": a, "rival": b, "diff": round(sums.sum() / cnt.sum(), 4),
                 "ci_low": round(lo, 4), "ci_high": round(hi, 4)})
    print(f"{a:28s} - {b:30s} {rows[-1]['diff']:+.3f} [{lo:+.3f}, {hi:+.3f}]")
write("results/bootstrap_ci.csv", rows)

# 2. generic set from training techniques only ----------------------------------------
rows = []
for k, s in S.items():
    vals = {}
    for i, (train, val, test) in enumerate(folds13):
        _, generic = split_sets(ds, train, TAU)
        allowed = set(cids) - generic
        for t in test:
            lab = ds.qrels[t] - generic
            if lab:
                r = restrict(rank_from_scores(s[i]["test"][t]), allowed)
                vals[t] = per_query({t: r}, {t: lab}, ["ndcg@10"])["ndcg@10"][t]
    rows.append({"system": k, "techniques": len(vals), "specific_ndcg10_train_only_labels": round(float(np.mean(list(vals.values()))), 4),
                 "specific_ndcg10_full_mapping_labels": round(float(np.mean(list(nd[k].values()))), 4)})
    print(rows[-1])
write("results/train_only_labels.csv", rows)

# 3. other fold seeds (systems that need no GPU) -------------------------------------
def val_score(sc, train, val):
    _, generic = split_sets(ds, train, TAU)
    sp = set(cids) - generic
    single = {t: rank_from_scores(sc[t]) for t in val}
    o = np.mean(list(per_query(single, {t: ds.qrels[t] for t in val}, ["ndcg@10"])["ndcg@10"].values()))
    sq = {t: spec[t] for t in val if t in spec}
    s = np.mean(list(per_query({t: restrict(single[t], sp) for t in sq}, sq, ["ndcg@10"])["ndcg@10"].values()))
    return (o + s) / 2


def lookup(train, tids):
    pop = ds.popularity(train); cnt = collections.defaultdict(collections.Counter); n = collections.Counter()
    for t in train:
        for m, _, _ in ds.mitigations.get(t, []):
            n[m] += 1; cnt[m].update(ds.qrels[t])
    out = {}
    for t in tids:
        s = {c: 1e-3 * pop[c] for c in cids}
        for m, _, _ in ds.mitigations.get(t, []):
            for c, k in cnt[m].items():
                s[c] += k / n[m]
        out[t] = s
    return out


def ovr(train, val, test, bridge):
    vec = TfidfVectorizer(stop_words="english", sublinear_tf=True)
    Xtr = vec.fit_transform([ds.query_text(t, bridge) for t in train])
    Xva, Xte = (vec.transform([ds.query_text(t, bridge) for t in s]) for s in (val, test))
    Y = np.array([[int(c in ds.qrels[t]) for c in cids] for t in train])
    to = lambda M, tids: {t: dict(zip(cids, map(float, row))) for t, row in zip(tids, M)}
    best = None
    for C in (0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0):
        Pva, Pte = np.zeros((len(val), len(cids))), np.zeros((len(test), len(cids)))
        for j in range(len(cids)):
            k = Y[:, j].sum()
            if k == 0:
                continue
            if k == len(train):
                Pva[:, j] = Pte[:, j] = 1.0; continue
            m = LogisticRegression(C=C, max_iter=2000).fit(Xtr, Y[:, j])
            Pva[:, j], Pte[:, j] = m.predict_proba(Xva)[:, 1], m.predict_proba(Xte)[:, 1]
        v = val_score(to(Pva, val), train, val)
        if best is None or v > best[0]:
            best = (v, to(Pva, val), to(Pte, test))
    return best[1], best[2]


rows = []
for seed in (1, 2, 3, 4):
    folds = list(ds.grouped_folds(5, 0.2, seed))
    sys = {k: {} for k in ("Popularity", "Mitigation lookup", "Classifier (Q-basic)", "Classifier (Q-bridge)", "Lookup + classifier")}
    for i, (train, val, test) in enumerate(folds):
        pop = ds.popularity(train)
        sys["Popularity"][i] = {"test": {t: dict(pop) for t in test}}
        lv, lt = lookup(train, val), lookup(train, test)
        sys["Mitigation lookup"][i] = {"test": lt}
        _, cb = ovr(train, val, test, False)
        sys["Classifier (Q-basic)"][i] = {"test": cb}
        cv, ct = ovr(train, val, test, True)
        sys["Classifier (Q-bridge)"][i] = {"test": ct}

        def mixed(L, Cs, tids, lam):
            return {t: {c: (1 - lam) * minmax(L[t])[c] + lam * minmax(Cs[t])[c] for c in cids} for t in tids}
        lam = max([round(x, 1) for x in np.arange(0, 1.01, 0.1)], key=lambda l: val_score(mixed(lv, cv, val, l), train, val))
        sys["Lookup + classifier"][i] = {"test": mixed(lt, ct, test, lam)}
    for k, s in sys.items():
        v = specific_ndcg(folds, s)
        rows.append({"seed": seed, "system": k, "specific_ndcg10": round(float(np.mean(list(v.values()))), 4)})
        print(rows[-1])
write("results/fold_seeds.csv", rows)
