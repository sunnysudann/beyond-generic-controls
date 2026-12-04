"""Fusion: reciprocal rank fusion and prior fusion with a tuned weight lambda."""
from __future__ import annotations

import numpy as np

from .metrics import mean, per_query, rank_from_scores


def minmax(scores: dict) -> dict:
    v = np.array(list(scores.values()), dtype=float)
    lo, hi = v.min(), v.max()
    if hi - lo < 1e-12:
        return {k: 0.0 for k in scores}
    return {k: (x - lo) / (hi - lo) for k, x in scores.items()}


def rrf(*runs: dict, k: int = 60) -> dict:
    """Reciprocal rank fusion of several score dicts (tid -> cid -> score)."""
    out = {}
    for t in runs[0]:
        fused = {}
        for run in runs:
            for r, c in enumerate(rank_from_scores(run[t])):
                fused[c] = fused.get(c, 0.0) + 1.0 / (k + r + 1)
        out[t] = fused
    return out


def prior_fuse(text: dict, prior: dict, lam: float) -> dict:
    """s = (1 - lam) * minmax(text) + lam * minmax(prior), per query."""
    out = {}
    for t in text:
        a, b = minmax(text[t]), minmax(prior[t])
        out[t] = {c: (1 - lam) * a[c] + lam * b[c] for c in a}
    return out


def restrict_to_topk(scores: dict, first_stage: dict, k: int = 50) -> dict:
    """Keep reranker scores for first-stage top-k; push the rest below them."""
    out = {}
    for t in scores:
        full = rank_from_scores(first_stage[t])
        keep, rest = full[:k], full[k:]
        lo = min(scores[t][c] for c in keep) - 1.0
        tail = {c: lo - (i + 1) * 1e-6 for i, c in enumerate(rest)}
        out[t] = {**{c: scores[t][c] for c in keep}, **tail}
    return out


LAMBDAS = [round(x, 2) for x in np.arange(0.0, 1.0001, 0.05)]


def tune_lambda(text_val, prior_val, qrels_val, spec_val, objective="balanced"):
    """Pick lambda on validation techniques.

    objective='overall'  -> maximise overall nDCG@10
    objective='balanced' -> maximise harmonic mean of overall and specific nDCG@10
    """
    best, best_val, curve = None, -1.0, []
    for lam in LAMBDAS:
        fused = prior_fuse(text_val, prior_val, lam)
        run = {t: rank_from_scores(s) for t, s in fused.items()}
        o = mean(per_query(run, qrels_val, ["ndcg@10"]))["ndcg@10"]
        s = mean(per_query(run, spec_val, ["ndcg@10"]))["ndcg@10"] if spec_val else 0.0
        val = o if objective == "overall" else (2 * o * s / (o + s) if o + s else 0.0)
        curve.append((lam, o, s))
        if val > best_val + 1e-12:
            best, best_val = lam, val
    return best, curve
