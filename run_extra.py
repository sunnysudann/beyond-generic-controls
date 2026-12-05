"""Extra experiments asked for by a mock review.

1. Supervised multi-label baselines that predict controls from technique text alone:
   - one-vs-rest logistic regression on TF-IDF of the technique text
   - kNN label transfer: score a control by the similarity-weighted votes of the k most
     similar training techniques (TF-IDF cosine)
   Both are trained on each fold's training techniques; C and k are chosen on that fold's
   validation techniques (mean of overall and specific nDCG@10).
2. A stacked ranker that uses no mitigation text anywhere (Q-basic signals only, no
   mitigation chain, no bi-encoder trained on Q-bridge queries).

Usage:  python run_extra.py
Writes: scores/<system>.pkl, results/classifier_tuning.csv
"""
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import normalize

from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import per_query, rank_from_scores
from ctrlmap.runner import load_scores, save_scores
from ctrlmap.two_list import qrel_views, split_sets, restrict

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
TAU = 0.10
views = qrel_views(ds, TAU)
cids = ds.cids
EPS = 1e-9


def val_score(scores, train, val):
    """Mean of overall and specific nDCG@10 on validation techniques."""
    _, generic = split_sets(ds, train, TAU)
    spec = set(cids) - generic
    single = {t: rank_from_scores(scores[t]) for t in val}
    o = np.mean(list(per_query(single, {t: ds.qrels[t] for t in val}, ["ndcg@10"])["ndcg@10"].values()))
    sq = {t: views["specific"][t] for t in val if t in views["specific"]}
    s = np.mean(list(per_query({t: restrict(single[t], spec) for t in sq}, sq, ["ndcg@10"])["ndcg@10"].values()))
    return (o + s) / 2


def to_scores(mat, tids):
    # tiny id-order tiebreak so unseen controls keep a deterministic order
    return {t: {c: float(v) for c, v in zip(cids, row)} for t, row in zip(tids, mat)}


tuning = []
for bridge in (False, True):
    q = "Q-bridge" if bridge else "Q-basic"
    lr_out, knn_out = {}, {}
    for i, (train, val, test) in enumerate(folds):
        vec = TfidfVectorizer(stop_words="english", sublinear_tf=True)
        Xtr = vec.fit_transform([ds.query_text(t, bridge) for t in train])
        Xva = vec.transform([ds.query_text(t, bridge) for t in val])
        Xte = vec.transform([ds.query_text(t, bridge) for t in test])
        Y = np.array([[int(c in ds.qrels[t]) for c in cids] for t in train])

        # --- one-vs-rest logistic regression (controls never seen in training get 0)
        def ovr(C):
            P = lambda X: np.zeros((X.shape[0], len(cids)))
            Pva, Pte = P(Xva), P(Xte)
            for j in range(len(cids)):
                if Y[:, j].sum() == 0:
                    continue
                if Y[:, j].sum() == len(train):
                    Pva[:, j] = Pte[:, j] = 1.0
                    continue
                m = LogisticRegression(C=C, max_iter=2000).fit(Xtr, Y[:, j])
                Pva[:, j], Pte[:, j] = m.predict_proba(Xva)[:, 1], m.predict_proba(Xte)[:, 1]
            return Pva, Pte
        best = max(((C, *ovr(C)) for C in (0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0)),
                   key=lambda r: val_score(to_scores(r[1], val), train, val))
        lr_out[i] = {"val": to_scores(best[1], val), "test": to_scores(best[2], test)}
        print(f"{q} fold {i}: OvR LR C={best[0]}")
        tuning.append({"query": q, "fold": i, "system": "one-vs-rest LR", "parameter": "C", "value": best[0]})

        # --- kNN label transfer
        S_va = (normalize(Xva) @ normalize(Xtr).T).toarray()
        S_te = (normalize(Xte) @ normalize(Xtr).T).toarray()
        def knn(S, k):
            out = np.zeros((S.shape[0], len(cids)))
            for r in range(S.shape[0]):
                nn = np.argsort(-S[r])[:k]
                out[r] = (S[r, nn][:, None] * Y[nn]).sum(0)
            return out
        bk = max((1, 3, 5, 10, 20, 40, 80, 160), key=lambda k: val_score(to_scores(knn(S_va, k), val), train, val))
        knn_out[i] = {"val": to_scores(knn(S_va, bk), val), "test": to_scores(knn(S_te, bk), test)}
        print(f"{q} fold {i}: kNN k={bk}")
        tuning.append({"query": q, "fold": i, "system": "kNN label transfer", "parameter": "k", "value": bk})
    save_scores(f"scores/Classifier: one-vs-rest logistic regression ({q}).pkl", lr_out)
    save_scores(f"scores/Classifier: kNN label transfer ({q}).pkl", knn_out)

import csv
with open("results/classifier_tuning.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(tuning[0])); w.writeheader(); w.writerows(tuning)

# --- 2. stacked ranker with no mitigation text anywhere
cache = {}
S = lambda n: cache.setdefault(n, load_scores(f"scores/{n}.pkl"))
NOMIT = ["TF-IDF (Q-basic)", "BM25 (Q-basic)", "Dense BGE-base (Q-basic)", "Cross-encoder fine-tuned (Q-basic)"]


def feats(i, split, t, systems, pop):
    cols = []
    for n in systems:
        s = S(n)[i][split][t]; a = minmax(s)
        r = {c: k for k, c in enumerate(rank_from_scores(s))}
        cols += [[a[c] for c in cids], [1.0 / (1 + r[c]) for c in cids]]
    first = minmax(S(systems[0])[i][split][t])
    cols += [[pop[c] for c in cids], [pop[c] * first[c] for c in cids]]
    return np.array(cols).T


fs = {}
for i, (train, val, test) in enumerate(folds):
    pop = ds.popularity(train)
    X = np.vstack([feats(i, "val", t, NOMIT, pop) for t in val])
    y = np.concatenate([[int(c in ds.qrels[t]) for c in cids] for t in val])
    clf = LogisticRegression(max_iter=5000, C=1.0).fit(X, y)
    fs[i] = {s: {t: dict(zip(cids, clf.predict_proba(feats(i, s, t, NOMIT, pop))[:, 1]))
                 for t in (val if s == "val" else test)} for s in ("val", "test")}
save_scores("scores/Stacked ranker without mitigation text (Q-basic signals + prior).pkl", fs)
print("done")
