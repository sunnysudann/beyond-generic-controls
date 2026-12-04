"""Head-to-head tests: the proposed method vs each competitor, per view and metric.

Wilcoxon signed-rank (two-sided) on per-technique values, Holm-corrected across
competitors within each view x metric. Also reports mean difference and
win / tie / loss counts over techniques.

Usage:  python compare_pairs.py [--method NAME] [--tau 0.10]
Writes: results/pairwise<tag>_tau<tau>.csv
"""
import argparse
import csv

import numpy as np

from ctrlmap.data import load_dataset
from ctrlmap.metrics import holm, paired_test, per_query
from ctrlmap.runner import load_scores
from ctrlmap.two_list import qrel_views, two_list_runs

ap = argparse.ArgumentParser()
ap.add_argument("--method", default="Stacked ranker (all text signals + prior)")
ap.add_argument("--tau", type=float, default=0.10)
ap.add_argument("--tag", default="")
ap.add_argument("--rivals", nargs="*", default=[
    "Popularity",
    "Learned ranker (TF-IDF + prior)",
    "Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior)",
    "Lee et al. 2026 (reproduction)",
    "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)",
    "Cross-encoder fine-tuned + prior mix (Q-bridge)",
    "Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge)",
    "Cross-encoder fine-tuned (Q-bridge)",
    "Hybrid RRF BM25+TF-IDF+Dense (Q-bridge)",
    "TF-IDF (Q-bridge)",
])
args = ap.parse_args()

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
views = qrel_views(ds, args.tau)
METRICS = ["ndcg@10", "recall@20"]


def per_view(name):
    g, s, single = two_list_runs(ds, folds, load_scores(f"scores/{name}.pkl"), args.tau)
    return {"overall": per_query(single, views["overall"], METRICS),
            "generic": per_query(g, views["generic"], METRICS),
            "specific": per_query(s, views["specific"], METRICS)}


me = per_view(args.method)
rivals = {r: per_view(r) for r in args.rivals}
rows = []
for view in ("overall", "generic", "specific"):
    for m in METRICS:
        p = {r: paired_test(me[view][m], rivals[r][view][m]) for r in rivals}
        adj = holm(p)
        for r in rivals:
            keys = sorted(me[view][m])
            a = np.array([me[view][m][k] for k in keys]); b = np.array([rivals[r][view][m][k] for k in keys])
            rows.append({"view": view, "metric": m, "rival": r, "method_mean": round(a.mean(), 4),
                         "rival_mean": round(b.mean(), 4), "diff": round(a.mean() - b.mean(), 4),
                         "wins": int((a > b + 1e-12).sum()), "ties": int((abs(a - b) <= 1e-12).sum()),
                         "losses": int((a < b - 1e-12).sum()), "p_holm": adj[r]})
out = f"results/pairwise{args.tag}_tau{args.tau:.2f}.csv"
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"method: {args.method}   tau={args.tau}")
for r in rows:
    if r["metric"] == "ndcg@10" or r["view"] == "specific":
        sig = "*" if r["p_holm"] < 0.05 else " "
        print(f"{r['view']:8s} {r['metric']:9s} vs {r['rival'][:52]:52s} diff {r['diff']:+.3f}  "
              f"W/T/L {r['wins']:3d}/{r['ties']:3d}/{r['losses']:3d}  p {r['p_holm']:.2g}{sig}")
