"""Checks asked for in review (tau = 10% unless noted).

1. Classifier on mitigation text: one-vs-rest logistic regression on TF-IDF of the
   technique's mitigation names and technique-specific mitigation text only (no attack
   description). C is chosen per fold on validation techniques. Saved as a system.
2. Results by mitigation support: test techniques grouped by how many training techniques
   share their best-covered mitigation (none listed, 0, 1-9, 10-29, 30+).
3. Stack training data: a stack of TF-IDF, BM25 and the prior (Q-bridge), trained (a) on
   validation techniques only, as in the paper, and (b) on all training techniques, with the
   prior for each training technique computed on the other inner folds.
4. Propensity-scored nDCG@10 (Jain et al., 2016) on the full ranking: each expert control
   is weighted by 1/p, with p from the control's frequency in the fold's training techniques
   (A = 0.55, B = 1.5), normalised by the best possible ranking of the technique's controls.

Usage:  python review_checks.py   (after run_lookup.py)
Writes: scores/Classifier: one-vs-rest logistic regression (mitigation text).pkl,
        scores/Stack TF-IDF + BM25 + prior (validation only).pkl,
        scores/Stack TF-IDF + BM25 + prior (all training techniques).pkl,
        results/by_mitigation_support.csv, results/stack_training_data.csv, results/psndcg.csv
"""
import collections
import csv
import math

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import paired_test, per_query, rank_from_scores
from ctrlmap.runner import load_scores, save_scores
from ctrlmap.systems import BM25System, TfidfSystem
from ctrlmap.two_list import qrel_views, restrict, split_sets, two_list_runs

TAU = 0.10
ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
cids = ds.cids
spec = qrel_views(ds, TAU)["specific"]


def write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def specific(scores):
    _, s, _ = two_list_runs(ds, folds, scores, TAU)
    return per_query(s, spec, ["ndcg@10"])["ndcg@10"]


def val_score(sc, train, val):
    _, generic = split_sets(ds, train, TAU)
    sp = set(cids) - generic
    single = {t: rank_from_scores(sc[t]) for t in val}
    o = np.mean(list(per_query(single, {t: ds.qrels[t] for t in val}, ["ndcg@10"])["ndcg@10"].values()))
    sq = {t: spec[t] for t in val if t in spec}
    s = np.mean(list(per_query({t: restrict(single[t], sp) for t in sq}, sq, ["ndcg@10"])["ndcg@10"].values()))
    return (o + s) / 2


# 1. classifier on mitigation text ---------------------------------------------------
def mit_text(t):
    return " ".join(f"{name}. {text}" for _, name, text in ds.mitigations.get(t, [])) or "none"


NAME_MT = "Classifier: one-vs-rest logistic regression (mitigation text)"
mt = {}
for i, (train, val, test) in enumerate(folds):
    vec = TfidfVectorizer(stop_words="english", sublinear_tf=True)
    Xtr = vec.fit_transform([mit_text(t) for t in train])
    Xva, Xte = (vec.transform([mit_text(t) for t in s]) for s in (val, test))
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
            best = (v, C, to(Pva, val), to(Pte, test))
    mt[i] = {"val": best[2], "test": best[3]}
    print(f"fold {i}: mitigation-text classifier C={best[1]}")
save_scores(f"scores/{NAME_MT}.pkl", mt)

# 2. results by mitigation support ---------------------------------------------------
SYS = {"Popularity": "Popularity", "Stacked ranker": "Stacked ranker (all text signals + prior)",
       "Text classifier (Q-bridge)": "Classifier: one-vs-rest logistic regression (Q-bridge)",
       "Text classifier (Q-basic)": "Classifier: one-vs-rest logistic regression (Q-basic)",
       "Classifier on mitigation text": NAME_MT,
       "Mitigation lookup": "Mitigation lookup", "Lookup + text classifier": "Mitigation lookup + classifier (tuned mix)"}
nd = {k: specific(load_scores(f"scores/{v}.pkl")) for k, v in SYS.items()}
support = {}
for train, val, test in folds:
    n = collections.Counter(m for t in train for m, _, _ in ds.mitigations.get(t, []))
    for t in test:
        ms = [m for m, _, _ in ds.mitigations.get(t, [])]
        support[t] = None if not ms else max(n[m] for m in ms)


def band(s):
    if s is None:
        return "no mitigations listed"
    return "0" if s == 0 else "1-9" if s < 10 else "10-29" if s < 30 else "30+"


rows = []
for b in ["no mitigations listed", "0", "1-9", "10-29", "30+"]:
    ts = [t for t in spec if band(support[t]) == b]
    if not ts:
        continue
    row = {"band": b, "techniques": len(ts)}
    for k in SYS:
        row[k] = round(float(np.mean([nd[k][t] for t in ts])), 4)
    rows.append(row)
    print(row)
write("results/by_mitigation_support.csv", rows)
r = {"band": "all", "techniques": len(spec)}
r.update({k: round(float(np.mean(list(nd[k].values()))), 4) for k in SYS})
print(r)

# 3. stack training data ------------------------------------------------------------
tf, bm = TfidfSystem(ds), BM25System(ds)
TF, BM = tf.scores(ds.tids, bridge=True), bm.scores(ds.tids, bridge=True)


def feats(t, pop):
    cols = []
    for s in (TF[t], BM[t]):
        a = minmax(s); rk = {c: k for k, c in enumerate(rank_from_scores(s))}
        cols += [[a[c] for c in cids], [1.0 / (1 + rk[c]) for c in cids]]
    a = minmax(TF[t]); p = [pop[c] for c in cids]
    cols += [p, [pop[c] * a[c] for c in cids]]
    return np.array(cols).T


def fit(rows_):
    X = np.vstack([feats(t, pop) for t, pop in rows_])
    y = np.concatenate([[int(c in ds.qrels[t]) for c in cids] for t, _ in rows_])
    return LogisticRegression(max_iter=5000, C=1.0).fit(X, y)


va, al = {}, {}
for i, (train, val, test) in enumerate(folds):
    pop = ds.popularity(train)
    m_val = fit([(t, pop) for t in val])
    # inner 5-fold over all training techniques (train + val), grouped by parent
    alltr = list(train) + list(val)
    groups = collections.defaultdict(list)
    for t in alltr:
        groups[ds.techniques[t]["parent"]].append(t)
    keys = sorted(groups); np.random.default_rng(100 + i).shuffle(keys)
    inner = [keys[j::5] for j in range(5)]
    rows_ = []
    for ks in inner:
        held = [t for k in ks for t in groups[k]]
        rest = [t for t in alltr if t not in set(held)]
        p_in = ds.popularity(rest)
        rows_ += [(t, p_in) for t in held]
    pop_all = ds.popularity(alltr)
    m_all = fit(rows_)
    va[i] = {"test": {t: dict(zip(cids, m_val.predict_proba(feats(t, pop))[:, 1])) for t in test}}
    al[i] = {"test": {t: dict(zip(cids, m_all.predict_proba(feats(t, pop_all))[:, 1])) for t in test}}
save_scores("scores/Stack TF-IDF + BM25 + prior (validation only).pkl", va)
save_scores("scores/Stack TF-IDF + BM25 + prior (all training techniques).pkl", al)
rows = []
for name, sc in (("validation only", va), ("all training techniques", al)):
    o, s, _ = two_list_runs(ds, folds, sc, TAU)
    ov = per_query(o, {t: ds.qrels[t] for t in ds.tids}, ["ndcg@10"])["ndcg@10"]
    sp = per_query(s, spec, ["ndcg@10", "recall@20"])
    rows.append({"trained_on": name, "overall_ndcg10": round(float(np.mean(list(ov.values()))), 4),
                 "specific_ndcg10": round(float(np.mean(list(sp["ndcg@10"].values()))), 4),
                 "specific_recall20": round(float(np.mean(list(sp["recall@20"].values()))), 4)})
    rows[-1]["_spec"] = sp["ndcg@10"]
p = paired_test(rows[1]["_spec"], rows[0]["_spec"])
for r_ in rows:
    del r_["_spec"]
rows[1]["p_vs_validation_only"] = p; rows[0]["p_vs_validation_only"] = ""
print(rows)
write("results/stack_training_data.csv", rows)

# 4. propensity-scored nDCG@10 --------------------------------------------------------
PS = {"Popularity": "Popularity", "TF-IDF": "TF-IDF (Q-bridge)",
      "Lee et al. (reproduction)": "Lee et al. 2026 (reproduction)",
      "SMSI-style bi-encoder": "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)",
      "Stacked ranker": "Stacked ranker (all text signals + prior)",
      "Text classifier (Q-bridge)": "Classifier: one-vs-rest logistic regression (Q-bridge)",
      "Classifier on mitigation IDs": "Classifier: one-vs-rest logistic regression (mitigation IDs)",
      "Mitigation lookup": "Mitigation lookup", "Lookup + text classifier": "Mitigation lookup + classifier (tuned mix)"}
A, B = 0.55, 1.5
ps = {k: {} for k in PS}
for i, (train, val, test) in enumerate(folds):
    N = len(train)
    Cc = (math.log(N) - 1) * (B + 1) ** A
    cnt = collections.Counter(c for t in train for c in ds.qrels[t])
    prop = {c: 1.0 / (1 + Cc * math.exp(-A * math.log(cnt[c] + B))) for c in cids}
    for k, v in PS.items():
        sc = load_scores(f"scores/{v}.pkl")[i]["test"]
        for t in test:
            rel = ds.qrels[t]
            rank = rank_from_scores(sc[t])[:10]
            dcg = sum(1 / prop[c] / math.log2(r + 2) for r, c in enumerate(rank) if c in rel)
            ideal = sorted((1 / prop[c] for c in rel), reverse=True)[:10]
            idcg = sum(g / math.log2(r + 2) for r, g in enumerate(ideal))
            ps[k][t] = dcg / idcg
rows = []
best = ps["Lookup + text classifier"]
pv = {k: paired_test(best, ps[k]) for k in PS if k != "Lookup + text classifier"}
keys = sorted(pv, key=pv.get)
holm, m, run = {}, len(keys), 0.0
for j, k in enumerate(keys):
    run = max(run, min(1.0, (m - j) * pv[k])); holm[k] = run
for k in PS:
    rows.append({"system": k, "psndcg10": round(float(np.mean(list(ps[k].values()))), 4),
                 "p_holm_vs_lookup_plus_text": holm.get(k, "")})
    print(rows[-1])
write("results/psndcg.csv", rows)
