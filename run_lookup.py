"""Mitigation lookup baseline, and its mix with the one-vs-rest classifier.

Mitigation lookup: for a test technique, take its ATT&CK mitigations. For each mitigation,
count how often each control is mapped to the training techniques that list the same
mitigation, divided by the number of such techniques. A control's score is the sum over the
technique's mitigations. Ties (and techniques whose mitigations never occur in training)
fall back to the popularity prior. No text is read and nothing is tuned.

Lookup + classifier: (1 - lam) * minmax(lookup) + lam * minmax(classifier), with lam chosen
per fold on validation techniques (mean of overall and specific nDCG@10).

Classifier on mitigation IDs: one-vs-rest logistic regression whose only features are the
technique's mitigation IDs (one binary feature each); C is chosen per fold on validation
techniques, as for the text classifiers.

Usage:  python run_lookup.py   (after run_extra.py)
Writes: scores/Mitigation lookup.pkl, scores/Mitigation lookup + classifier (tuned mix).pkl,
        scores/Classifier: one-vs-rest logistic regression (mitigation IDs).pkl,
        results/lookup_mix_weights.csv
"""
import collections
import csv

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import MultiLabelBinarizer

from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import per_query, rank_from_scores
from ctrlmap.runner import load_scores, save_scores
from ctrlmap.two_list import qrel_views, restrict, split_sets

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
TAU = 0.10
cids = ds.cids
views = qrel_views(ds, TAU)


def lookup_scores(train, tids):
    pop = ds.popularity(train)
    count = collections.defaultdict(collections.Counter)
    n = collections.Counter()
    for t in train:
        for m, _, _ in ds.mitigations.get(t, []):
            n[m] += 1
            count[m].update(ds.qrels[t])
    out = {}
    for t in tids:
        s = {c: 1e-3 * pop[c] for c in cids}
        for m, _, _ in ds.mitigations.get(t, []):
            for c, k in count[m].items():
                s[c] += k / n[m]
        out[t] = s
    return out


def val_score(scores, train, val):
    _, generic = split_sets(ds, train, TAU)
    spec = set(cids) - generic
    single = {t: rank_from_scores(scores[t]) for t in val}
    o = np.mean(list(per_query(single, {t: ds.qrels[t] for t in val}, ["ndcg@10"])["ndcg@10"].values()))
    sq = {t: views["specific"][t] for t in val if t in views["specific"]}
    s = np.mean(list(per_query({t: restrict(single[t], spec) for t in sq}, sq, ["ndcg@10"])["ndcg@10"].values()))
    return (o + s) / 2


if __name__ == "__main__":
    clf = load_scores("scores/Classifier: one-vs-rest logistic regression (Q-bridge).pkl")
    look, mix, weights = {}, {}, []
    for i, (train, val, test) in enumerate(folds):
        look[i] = {"val": lookup_scores(train, val), "test": lookup_scores(train, test)}

        def mixed(split, tids, lam):
            out = {}
            for t in tids:
                a, b = minmax(look[i][split][t]), minmax(clf[i][split][t])
                out[t] = {c: (1 - lam) * a[c] + lam * b[c] for c in cids}
            return out
        grid = [round(x, 1) for x in np.arange(0, 1.01, 0.1)]
        lam = max(grid, key=lambda l: val_score(mixed("val", val, l), train, val))
        weights.append({"fold": i, "classifier_weight": lam})
        mix[i] = {"val": mixed("val", val, lam), "test": mixed("test", test, lam)}
        print(f"fold {i}: classifier weight {lam}")
    save_scores("scores/Mitigation lookup.pkl", look)
    save_scores("scores/Mitigation lookup + classifier (tuned mix).pkl", mix)

    # --- one-vs-rest logistic regression on mitigation IDs
    mids = lambda t: [m for m, _, _ in ds.mitigations.get(t, [])]
    mcl, chosen = {}, []
    for i, (train, val, test) in enumerate(folds):
        mlb = MultiLabelBinarizer().fit([mids(t) for t in ds.tids])
        Xtr, Xva, Xte = (mlb.transform([mids(t) for t in s]) for s in (train, val, test))
        Y = np.array([[int(c in ds.qrels[t]) for c in cids] for t in train])

        def ovr(C):
            Pva, Pte = np.zeros((len(val), len(cids))), np.zeros((len(test), len(cids)))
            for j in range(len(cids)):
                k = Y[:, j].sum()
                if k == 0:
                    continue
                if k == len(train):
                    Pva[:, j] = Pte[:, j] = 1.0; continue
                m = LogisticRegression(C=C, max_iter=2000).fit(Xtr, Y[:, j])
                Pva[:, j], Pte[:, j] = m.predict_proba(Xva)[:, 1], m.predict_proba(Xte)[:, 1]
            return Pva, Pte
        to = lambda M, tids: {t: dict(zip(cids, map(float, row))) for t, row in zip(tids, M)}
        best = max(((C, *ovr(C)) for C in (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0)),
                   key=lambda r: val_score(to(r[1], val), train, val))
        chosen.append(best[0])
        mcl[i] = {"val": to(best[1], val), "test": to(best[2], test)}
        print(f"fold {i}: mitigation-ID classifier C={best[0]}")
    save_scores("scores/Classifier: one-vs-rest logistic regression (mitigation IDs).pkl", mcl)
    for w, C in zip(weights, chosen):
        w["mitigation_id_classifier_C"] = C
    with open("results/lookup_mix_weights.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(weights[0])); w.writeheader(); w.writerows(weights)
