"""Two-list recommendation: a generic baseline list and a technique-specific list.

Finding behind this design: in one ranked list, generic controls (mapped to most
techniques) and technique-specific controls compete for the same top slots, so
any single list trades one off against the other (see analysis_tradeoff.py).

  generic list  = controls with training popularity >= tau, ranked by a learned
                  ranker over [text scores, prior, interactions]
  specific list = controls with training popularity <  tau, ranked by text score

Each list is evaluated on its own relevance set (generic / specific answers).
"""
from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegression

from .fusion import minmax
from .metrics import METRICS, holm, mean, paired_test, per_query, rank_from_scores


def split_sets(ds, train, tau):
    pop = ds.popularity(train)
    generic = {c for c in ds.cids if pop[c] >= tau}
    return pop, generic


def restrict(ranked: list, allowed: set) -> list:
    """Allowed controls first (in order), then the rest (kept so lists stay complete)."""
    return [c for c in ranked if c in allowed] + [c for c in ranked if c not in allowed]


def _features(text_scores_t, pop, cids):
    a = minmax(text_scores_t)
    rank = {c: r for r, c in enumerate(rank_from_scores(text_scores_t))}
    return np.array([[a[c], pop[c], pop[c] * a[c], 1.0 / (1 + rank[c])] for c in cids])


def learned_ranker(ds, train, text_all, pop):
    """Learned ranker: logistic regression on training techniques. text_all: tid -> cid -> score for
    ALL techniques from a zero-shot text system (or fold-appropriate scores)."""
    X = np.vstack([_features(text_all[t], pop, ds.cids) for t in train])
    y = np.concatenate([[int(c in ds.qrels[t]) for c in ds.cids] for t in train])
    clf = LogisticRegression(max_iter=3000).fit(X, y)
    return lambda tids: {t: dict(zip(ds.cids, clf.predict_proba(_features(text_all[t], pop, ds.cids))[:, 1]))
                         for t in tids}


def all_test_scores(fold_scores):
    """Merge test scores from every fold: tid -> scores (each technique is tested once)."""
    return {t: s for f in fold_scores.values() for t, s in f["test"].items()}


def two_list_runs(ds, folds, fold_scores, tau=0.10, generic_scores=None):
    """Return (generic_run, specific_run, single_run) for test techniques.

    fold_scores: the system's scores. generic_scores: optional separate fold
    scores to rank the generic list (e.g., learned ranker); default = same system.
    """
    gen_run, spec_run, single = {}, {}, {}
    for i, (train, val, test) in enumerate(folds):
        _, generic = split_sets(ds, train, tau)
        specific = set(ds.cids) - generic
        gs = (generic_scores or fold_scores)[i]["test"]
        for t in test:
            r = rank_from_scores(fold_scores[i]["test"][t])
            single[t] = r
            spec_run[t] = restrict(r, specific)
            gen_run[t] = restrict(rank_from_scores(gs[t]), generic)
    return gen_run, spec_run, single


def qrel_views(ds, tau=0.10):
    pop_all = ds.popularity(ds.tids)
    gen = {t: {c for c in ds.qrels[t] if pop_all[c] >= tau} for t in ds.tids}
    gen = {t: v for t, v in gen.items() if v}
    return {"overall": ds.qrels, "generic": gen, "specific": ds.specific_qrels(tau)}


def evaluate_two_list(ds, folds, systems: dict, tau=0.10, baseline="Popularity", metrics=METRICS):
    """systems: name -> (fold_scores, generic_fold_scores_or_None).

    Views: overall (single list vs all answers), generic (generic list vs generic
    answers), specific (specific list vs specific answers). p-values: Wilcoxon on
    per-query nDCG@10 vs baseline, Holm-corrected within each view.
    """
    views = qrel_views(ds, tau)
    pq = {}
    for name, (fs, gfs) in systems.items():
        g, s, single = two_list_runs(ds, folds, fs, tau, gfs)
        pq[name] = {"overall": per_query(single, views["overall"], metrics),
                    "generic": per_query(g, views["generic"], metrics),
                    "specific": per_query(s, views["specific"], metrics)}
    rows = []
    adj = {}
    for view in ("overall", "generic", "specific"):
        p = {n: paired_test(pq[n][view]["ndcg@10"], pq[baseline][view]["ndcg@10"]) for n in systems if n != baseline}
        adj[view] = holm(p)
    for name in systems:
        row = {"system": name}
        for view in ("overall", "generic", "specific"):
            for k, v in mean(pq[name][view]).items():
                row[f"{view}:{k}"] = v
            row[f"{view}:p"] = adj[view].get(name, float("nan"))
        rows.append(row)
    return rows, pq
