"""Evaluate every saved score file (classical + neural) in three views.

  overall  : the system's single ranked list vs all expert answers
  generic  : generic list (controls with training popularity >= tau) vs generic answers
  specific : specific list (controls with training popularity < tau) vs specific answers

Two-list method rows pair a generic ranker with a specific ranker (see TWO_LIST below).

Usage:  python evaluate_all.py [--tau 0.10]
Writes: results/main_table_tau<tau>.csv / .md
"""
import argparse
import csv
import glob
import os

from ctrlmap.data import load_dataset
from ctrlmap.runner import load_scores
from ctrlmap.two_list import evaluate_two_list

ap = argparse.ArgumentParser()
ap.add_argument("--tau", type=float, default=0.10)
args = ap.parse_args()

DATA = "data"
ds = load_dataset(f"{DATA}/enterprise-attack-16.1.json",
                  f"{DATA}/NIST_SP-800-53_rev5_catalog.json",
                  f"{DATA}/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(n_folds=5, val_frac=0.2, seed=13))

scores = {os.path.basename(p)[:-4]: load_scores(p) for p in sorted(glob.glob("scores/*.pkl"))}
# Every system is evaluated as one list (overall view) and as two lists, each list
# being its own ranking restricted to generic or specific controls.
systems = {name: (fs, None) for name, fs in scores.items()}

rows, _ = evaluate_two_list(ds, folds, systems, tau=args.tau)
rows.sort(key=lambda r: -r["specific:ndcg@10"])

os.makedirs("results", exist_ok=True)
out = f"results/main_table_tau{args.tau:.2f}"
with open(out + ".csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)

cols = [("overall:ndcg@10", "Overall nDCG@10"), ("overall:p", "p"),
        ("generic:ndcg@10", "Generic nDCG@10"), ("generic:p", "p"),
        ("specific:ndcg@10", "Specific nDCG@10"), ("specific:recall@20", "Specific R@20"),
        ("specific:p", "p")]
lines = ["| System | " + " | ".join(c[1] for c in cols) + " |",
         "| --- | " + " | ".join("---" for _ in cols) + " |"]
for r in rows:
    vals = []
    for k, _ in cols:
        v = r[k]
        vals.append("—" if v != v else (f"{v:.2g}" if k.endswith(":p") else f"{v:.3f}"))
    lines.append(f"| {r['system']} | " + " | ".join(vals) + " |")
md = "\n".join(lines)
open(out + ".md", "w").write(md + "\n")
v = {k: len(x) for k, x in __import__("ctrlmap.two_list", fromlist=["qrel_views"]).qrel_views(ds, args.tau).items()}
print(f"tau={args.tau}  queries per view: {v}")
print(md)
