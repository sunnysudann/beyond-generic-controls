"""Ranking metrics, per-query, plus paired significance tests with Holm correction."""
from __future__ import annotations

import math

import numpy as np
from scipy.stats import wilcoxon

METRICS = ["ndcg@10", "recall@10", "recall@20", "map@100", "mrr"]


def _ndcg(rank, rel, k=10):
    dcg = sum(1 / math.log2(i + 2) for i, c in enumerate(rank[:k]) if c in rel)
    ideal = sum(1 / math.log2(i + 2) for i in range(min(k, len(rel))))
    return dcg / ideal if ideal else 0.0


def _recall(rank, rel, k):
    return len(set(rank[:k]) & rel) / len(rel)


def _ap(rank, rel, k=100):
    hits, total = 0, 0.0
    for i, c in enumerate(rank[:k]):
        if c in rel:
            hits += 1
            total += hits / (i + 1)
    return total / min(len(rel), k)


def _rr(rank, rel):
    for i, c in enumerate(rank):
        if c in rel:
            return 1 / (i + 1)
    return 0.0


_FUNCS = {
    "ndcg@10": lambda r, s: _ndcg(r, s, 10),
    "recall@10": lambda r, s: _recall(r, s, 10),
    "recall@20": lambda r, s: _recall(r, s, 20),
    "map@100": lambda r, s: _ap(r, s, 100),
    "mrr": _rr,
}


def rank_from_scores(scores: dict) -> list:
    """Sort control ids by score descending; ties broken by id for determinism."""
    return [c for c, _ in sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))]


def per_query(run: dict, qrels: dict, metrics=METRICS) -> dict:
    """run: tid -> ranked list of cids. Returns metric -> {tid: value} over qrels' tids."""
    out = {m: {} for m in metrics}
    for t, rel in qrels.items():
        rank = run[t]
        for m in metrics:
            out[m][t] = _FUNCS[m](rank, rel)
    return out


def mean(pq: dict) -> dict:
    return {m: float(np.mean(list(v.values()))) for m, v in pq.items()}


def paired_test(a: dict, b: dict) -> float:
    """Two-sided Wilcoxon signed-rank on paired per-query values; 1.0 if identical."""
    keys = sorted(a)
    x = np.array([a[k] for k in keys]); y = np.array([b[k] for k in keys])
    if np.allclose(x, y):
        return 1.0
    return float(wilcoxon(x, y, zero_method="wilcox").pvalue)


def holm(pvalues: dict) -> dict:
    """Holm-Bonferroni adjusted p-values."""
    items = sorted(pvalues.items(), key=lambda kv: kv[1])
    m = len(items)
    adj, running = {}, 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adj[k] = running
    return adj
