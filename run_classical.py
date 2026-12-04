"""Score all classical systems on the 5 parent-grouped folds and save score files.

Usage:  python run_classical.py
Writes: scores/<system>.pkl, results/lambdas_classical.json
"""
import json
import os

from ctrlmap.data import load_dataset
from ctrlmap.runner import hybrid, save_scores, score_folds, with_prior, zero_shot
from ctrlmap.systems import BM25System, TfidfSystem, popularity_scores, random_scores
from ctrlmap.two_list import all_test_scores, learned_ranker

DATA = "data"
ds = load_dataset(f"{DATA}/enterprise-attack-16.1.json",
                  f"{DATA}/NIST_SP-800-53_rev5_catalog.json",
                  f"{DATA}/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(n_folds=5, val_frac=0.2, seed=13))

bm25 = BM25System(ds, guidance=True)
tfidf = TfidfSystem(ds, guidance=True)

S = {}
S["Random"] = score_folds(folds, zero_shot(lambda tids: random_scores(ds, tids)))
S["Popularity"] = score_folds(folds, lambda tr, va, te: (popularity_scores(ds, tr, va),
                                                          popularity_scores(ds, tr, te)))
S["TF-IDF (Q-basic)"] = score_folds(folds, zero_shot(lambda t: tfidf.scores(t, bridge=False)))
S["TF-IDF (Q-bridge)"] = score_folds(folds, zero_shot(lambda t: tfidf.scores(t, bridge=True)))
S["BM25 (Q-basic)"] = score_folds(folds, zero_shot(lambda t: bm25.scores(t, bridge=False)))
S["BM25 (Q-bridge)"] = score_folds(folds, zero_shot(lambda t: bm25.scores(t, bridge=True)))
S["RRF(BM25, TF-IDF) (Q-bridge)"] = hybrid(S["BM25 (Q-bridge)"], S["TF-IDF (Q-bridge)"])

# Single-list prior mixing (lambda tuned on validation), kept as baselines
lams = {}
for base in ["TF-IDF (Q-bridge)"]:
    for obj in ["balanced", "overall"]:
        name = f"{base} + prior mix [{obj}]"
        S[name], lams[name] = with_prior(ds, folds, S[base], objective=obj)

# Learned generic ranker over TF-IDF (Q-bridge) features + training-fold prior
text_all = all_test_scores(S["TF-IDF (Q-bridge)"])  # zero-shot: same scores in every fold
ltr = {}
for i, (train, val, test) in enumerate(folds):
    rank = learned_ranker(ds, train, text_all, ds.popularity(train))
    ltr[i] = {"val": rank(val), "test": rank(test)}
S["Learned ranker (TF-IDF + prior)"] = ltr

for name, fs in S.items():
    save_scores(f"scores/{name}.pkl", fs)
os.makedirs("results", exist_ok=True)
json.dump({k: [float(x) for x in v] for k, v in lams.items()}, open("results/lambdas_classical.json", "w"), indent=1)
print("saved", len(S), "systems; lambdas:", lams)
