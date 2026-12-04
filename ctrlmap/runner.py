"""Fold-wise scoring, saving and evaluation.

A "score file" is a pickle: {fold_index: {"val": {tid: {cid: score}}, "test": {...}}}.
Classical systems are scored here; neural systems are scored in the Colab
notebook and saved in the same format, so one evaluation script reads both.
"""
from __future__ import annotations

import os
import pickle

from .fusion import prior_fuse, rrf, tune_lambda
from .metrics import METRICS, holm, mean, paired_test, per_query, rank_from_scores
from .systems import popularity_scores


def save_scores(path, fold_scores):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(fold_scores, f)


def load_scores(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def score_folds(folds, fn):
    """fn(train, val, test) -> (val_scores, test_scores)."""
    out = {}
    for i, (train, val, test) in enumerate(folds):
        v, te = fn(train, val, test)
        out[i] = {"val": v, "test": te}
    return out


def zero_shot(fn):
    """Wrap a fold-independent scorer fn(tids) -> scores."""
    return lambda train, val, test: (fn(val), fn(test))


def with_prior(ds, folds, text_scores, tau=0.10, objective="balanced"):
    """Fuse a text system with the training-fold popularity prior; lambda tuned on val."""
    out, lams = {}, []
    for i, (train, val, test) in enumerate(folds):
        pv = popularity_scores(ds, train, val)
        pt = popularity_scores(ds, train, test)
        qv = {t: ds.qrels[t] for t in val}
        sv = ds.specific_qrels(tau, val)
        lam, _ = tune_lambda(text_scores[i]["val"], pv, qv, sv, objective)
        lams.append(lam)
        out[i] = {"val": prior_fuse(text_scores[i]["val"], pv, lam),
                  "test": prior_fuse(text_scores[i]["test"], pt, lam)}
    return out, lams


def hybrid(a_scores, b_scores, k=60):
    return {i: {s: rrf(a_scores[i][s], b_scores[i][s], k=k) for s in ("val", "test")} for i in a_scores}


def test_run(fold_scores):
    """Concatenate test rankings across folds -> {tid: ranked cids}."""
    run = {}
    for f in fold_scores.values():
        for t, s in f["test"].items():
            run[t] = rank_from_scores(s)
    return run


def evaluate(ds, systems: dict, tau=0.10, baseline="Popularity", metrics=METRICS):
    """systems: name -> fold_scores. Returns rows with means and Holm-adjusted p vs baseline."""
    overall_q = ds.qrels
    spec_q = ds.specific_qrels(tau)
    pq = {}
    for name, fs in systems.items():
        run = test_run(fs)
        pq[name] = {"overall": per_query(run, overall_q, metrics), "specific": per_query(run, spec_q, metrics)}
    rows = []
    pv = {"overall": {}, "specific": {}}
    for name in systems:
        if name == baseline:
            continue
        for view in pv:
            pv[view][name] = paired_test(pq[name][view]["ndcg@10"], pq[baseline][view]["ndcg@10"])
    adj = {view: holm(pv[view]) for view in pv}
    for name in systems:
        row = {"system": name}
        for view in ("overall", "specific"):
            m = mean(pq[name][view])
            for k, v in m.items():
                row[f"{view}:{k}"] = v
            row[f"{view}:p_vs_{baseline}"] = adj[view].get(name, float("nan"))
        rows.append(row)
    return rows, pq
