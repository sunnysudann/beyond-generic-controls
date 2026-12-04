"""Analyses on saved score files (works for classical now; neural systems join when present).

  1. Single-list trade-off: overall vs specific nDCG@10 for linear prior mixing (lambda sweep)
     and slot reservation (number of top-10 slots given to specific controls).
  2. Threshold sensitivity: key systems at tau = 0.05, 0.10, 0.15, 0.20.
  3. Per-tactic breakdown of the specific-list nDCG@10.

Usage:  python run_analyses.py [--text "TF-IDF (Q-bridge)"] [--ranker "Learned ranker (TF-IDF + prior)"]
Writes: results/tradeoff<tag>.csv, results/threshold_sensitivity<tag>.csv, results/per_tactic<tag>.csv
"""
import argparse
import collections
import csv

import numpy as np

from ctrlmap.data import load_dataset
from ctrlmap.fusion import LAMBDAS, prior_fuse
from ctrlmap.metrics import mean, per_query, rank_from_scores
from ctrlmap.runner import load_scores
from ctrlmap.systems import popularity_scores
from ctrlmap.two_list import evaluate_two_list, qrel_views, two_list_runs

ap = argparse.ArgumentParser()
ap.add_argument("--text", default="TF-IDF (Q-bridge)")
ap.add_argument("--ranker", default="Learned ranker (TF-IDF + prior)")
ap.add_argument("--tag", default="", help="suffix for output files, e.g. _neural")
args = ap.parse_args()

ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
TAU = 0.10
txt, ltr, pop_fs = (load_scores(f"scores/{n}.pkl") for n in (args.text, args.ranker, "Popularity"))


def write(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


# 1. single-list trade-off -------------------------------------------------------
def slot_fuse(gen_scores, text_scores, pop, s, k=10):
    generic = {c for c in ds.cids if pop[c] >= TAU}
    out = {}
    for t in gen_scores:
        g = [c for c in rank_from_scores(gen_scores[t]) if c in generic]
        sp = [c for c in rank_from_scores(text_scores[t]) if c not in generic]
        pos = set(np.linspace(1, k - 1, s).round().astype(int)) if s else set()
        order, gi, si = [], 0, 0
        for r in range(len(ds.cids)):
            if (r in pos and si < len(sp)) or gi >= len(g):
                order.append(sp[si]); si += 1
            else:
                order.append(g[gi]); gi += 1
        out[t] = {c: -r for r, c in enumerate(order)}
    return out


views = qrel_views(ds, TAU)


def single_list_scores(sc):
    run = {t: rank_from_scores(sc[t]) for t in ds.tids}
    o = mean(per_query(run, views["overall"], ["ndcg@10"]))["ndcg@10"]
    s = mean(per_query(run, views["specific"], ["ndcg@10"]))["ndcg@10"]
    return o, s


rows = []
for lam in LAMBDAS:
    sc = {}
    for i, (tr, va, te) in enumerate(folds):
        sc.update(prior_fuse(txt[i]["test"], popularity_scores(ds, tr, te), lam))
    o, s = single_list_scores(sc)
    rows.append({"method": "linear prior mixing", "setting": lam, "overall_ndcg10": round(o, 4), "specific_ndcg10": round(s, 4)})
for k in range(0, 11):
    sc = {}
    for i, (tr, va, te) in enumerate(folds):
        sc.update(slot_fuse(ltr[i]["test"], txt[i]["test"], ds.popularity(tr), k))
    o, s = single_list_scores(sc)
    rows.append({"method": "slot reservation", "setting": k, "overall_ndcg10": round(o, 4), "specific_ndcg10": round(s, 4)})
write(f"results/tradeoff{args.tag}.csv", rows)
print("1. trade-off curve written:", len(rows), "points")

# 2. threshold sensitivity ------------------------------------------------------
key = ["Popularity", args.text, args.ranker]
systems = {n: (load_scores(f"scores/{n}.pkl"), None) for n in key}
rows = []
for tau in [0.05, 0.10, 0.15, 0.20]:
    res, _ = evaluate_two_list(ds, folds, systems, tau=tau)
    for r in res:
        rows.append({"tau": tau, "system": r["system"], "generic_ndcg10": round(r["generic:ndcg@10"], 4),
                     "specific_ndcg10": round(r["specific:ndcg@10"], 4), "specific_p": r["specific:p"]})
write(f"results/threshold_sensitivity{args.tag}.csv", rows)
print("2. threshold sensitivity:")
for r in rows:
    print(f"   tau={r['tau']:.2f} {r['system']:34s} generic {r['generic_ndcg10']:.3f} specific {r['specific_ndcg10']:.3f}")

# 3. per-tactic breakdown of the specific list ----------------------------------
rows = []
for name in key:
    _, spec_run, _ = two_list_runs(ds, folds, load_scores(f"scores/{name}.pkl"), TAU)
    pq = per_query(spec_run, views["specific"], ["ndcg@10"])["ndcg@10"]
    by = collections.defaultdict(list)
    for t, v in pq.items():
        for tac in ds.techniques[t]["tactics"]:
            by[tac].append(v)
    for tac, vals in sorted(by.items()):
        rows.append({"system": name, "tactic": tac, "n": len(vals), "specific_ndcg10": round(float(np.mean(vals)), 4)})
write(f"results/per_tactic{args.tag}.csv", rows)
print("3. per-tactic (specific list, nDCG@10):")
tabs = collections.defaultdict(dict)
for r in rows:
    tabs[r["tactic"]][r["system"]] = (r["specific_ndcg10"], r["n"])
for tac, d in sorted(tabs.items(), key=lambda kv: -kv[1][args.ranker][1]):
    print(f"   {tac:22s} n={d[args.ranker][1]:3d}  " + "  ".join(f"{s[:18]:18s} {d[s][0]:.3f}" for s in key))
