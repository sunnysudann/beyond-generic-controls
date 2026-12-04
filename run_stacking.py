"""Stacked learned ranker: combine several systems' scores with the popularity prior.

For each fold, a logistic regression is trained on that fold's VALIDATION techniques,
whose scores from every system (including fine-tuned models) are out-of-sample, and is
applied to the fold's test techniques. A control version uses only TF-IDF + prior with
the same training set, so any gain is from the extra signals, not the training split.

Usage:  python run_stacking.py
Writes: scores/Stacked ranker (...).pkl
"""
import numpy as np
from sklearn.linear_model import LogisticRegression

from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import rank_from_scores
from ctrlmap.runner import load_scores, save_scores

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))

SETS = {
    "Stacked ranker (TF-IDF + prior, trained on validation)": ["TF-IDF (Q-bridge)"],
    "Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior)": ["TF-IDF (Q-bridge)", "Cross-encoder fine-tuned (Q-bridge)"],
    "Stacked ranker (all text signals + prior)": ["TF-IDF (Q-bridge)", "BM25 (Q-bridge)", "Dense BGE-base (Q-bridge)",
                                                  "Cross-encoder fine-tuned (Q-bridge)",
                                                  "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)",
                                                  "Lee et al. 2026 (reproduction)"],
}
FULL = SETS["Stacked ranker (all text signals + prior)"]
SHORT = {"TF-IDF (Q-bridge)": "TF-IDF", "BM25 (Q-bridge)": "BM25", "Dense BGE-base (Q-bridge)": "Dense BGE",
         "Cross-encoder fine-tuned (Q-bridge)": "fine-tuned cross-encoder",
         "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)": "fine-tuned bi-encoder",
         "Lee et al. 2026 (reproduction)": "Lee et al."}
# Ablations: drop one text signal at a time, or drop the prior (USE_PRIOR False)
for name in FULL:
    SETS[f"Ablation: stack without {SHORT[name]}"] = [s for s in FULL if s != name]
SETS["Ablation: stack without prior"] = FULL
NO_PRIOR = {"Ablation: stack without prior"}
# Lean stack: chosen AFTER the ablation (post hoc); the full stack is the main method
SETS["Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior)"] = [
    "TF-IDF (Q-bridge)", "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)", "Lee et al. 2026 (reproduction)"]
cache = {}


def S(name):
    if name not in cache:
        cache[name] = load_scores(f"scores/{name}.pkl")
    return cache[name]


def features(i, split, t, systems, pop, use_prior=True):
    cols = []
    for name in systems:
        s = S(name)[i][split][t]
        a = minmax(s)
        r = {c: k for k, c in enumerate(rank_from_scores(s))}
        cols.append([a[c] for c in ds.cids])
        cols.append([1.0 / (1 + r[c]) for c in ds.cids])
    if use_prior:
        p = [pop[c] for c in ds.cids]
        first = minmax(S(systems[0])[i][split][t])
        cols += [p, [pop[c] * first[c] for c in ds.cids]]
    return np.array(cols).T


for out_name, systems in SETS.items():
    up = out_name not in NO_PRIOR
    fs = {}
    for i, (train, val, test) in enumerate(folds):
        pop = ds.popularity(train)
        X = np.vstack([features(i, "val", t, systems, pop, up) for t in val])
        y = np.concatenate([[int(c in ds.qrels[t]) for c in ds.cids] for t in val])
        clf = LogisticRegression(max_iter=5000, C=1.0).fit(X, y)
        fs[i] = {"val": {}, "test": {t: dict(zip(ds.cids, clf.predict_proba(features(i, "test", t, systems, pop, up))[:, 1]))
                                     for t in test}}
        fs[i]["val"] = {t: dict(zip(ds.cids, clf.predict_proba(features(i, "val", t, systems, pop, up))[:, 1])) for t in val}
    save_scores(f"scores/{out_name}.pkl", fs)
    print("saved", out_name)
