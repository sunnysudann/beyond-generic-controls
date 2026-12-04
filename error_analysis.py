"""Error analysis of the stacked ranker on the technique-specific list (tau = 10%).

  1. Worked examples: top-5 specific controls from Popularity, TF-IDF and the stack.
  2. Outcome distribution: how often no specific control reaches the top 10.
  3. Most-missed specific controls and most frequent false positives.
  4. What makes a technique hard: sub-technique vs parent, number of specific answers,
     description length, number of mitigations, tactic.
  5. Confusable controls: false positives in the same family as a missed answer.
  6. Possible annotation gaps: top-5 false positives that experts mapped to the
     technique's parent or a sibling sub-technique.

Usage:  python error_analysis.py
Writes: results/error_analysis.md
"""
import collections

import numpy as np
from scipy.stats import spearmanr

from ctrlmap.data import load_dataset
from ctrlmap.metrics import per_query
from ctrlmap.runner import load_scores
from ctrlmap.two_list import qrel_views, two_list_runs

TAU = 0.10
import sys
STACK = sys.argv[1] if len(sys.argv) > 1 else "Stacked ranker (all text signals + prior)"
OUT = sys.argv[2] if len(sys.argv) > 2 else "results/error_analysis.md"
ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(5, 0.2, 13))
spec = qrel_views(ds, TAU)["specific"]
title = {c: ds.controls[c]["title"] for c in ds.cids}
out = []


def runs(name):
    _, s, _ = two_list_runs(ds, folds, load_scores(f"scores/{name}.pkl"), TAU)
    return s


R = {n: runs(n) for n in ["Popularity", "TF-IDF (Q-bridge)", STACK]}
pq = per_query(R[STACK], spec, ["ndcg@10", "recall@10"])
nd = pq["ndcg@10"]

# 1. worked examples ---------------------------------------------------------------
out.append("## 1. Worked examples (top 5 of the specific list; ✓ = expert answer)\n")
for t in ["T1110", "T1110.003", "T1566.001", "T1078", "T1059.001"]:
    if t not in spec:
        continue
    out.append(f"**{t} {ds.techniques[t]['name']}** — specific answers: "
               + ", ".join(f"{c} {title[c]}" for c in sorted(spec[t])) + "\n")
    out.append("| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |\n| --- | --- | --- | --- |")
    for k in range(5):
        cells = []
        for n in R:
            c = R[n][t][k]
            cells.append(f"{'✓ ' if c in spec[t] else ''}{c} {title[c]}")
        out.append(f"| {k + 1} | " + " | ".join(cells) + " |")
    out.append("")

# 2. outcome distribution ----------------------------------------------------------
v = np.array(list(nd.values()))
r10 = np.array([pq["recall@10"][t] for t in nd])
out.append("## 2. Outcome distribution (stacked ranker, specific list)\n")
out.append(f"- Techniques with at least one specific answer: {len(v)}")
out.append(f"- No specific answer in the top 10: {(r10 == 0).sum()} ({100 * (r10 == 0).mean():.0f}%)")
out.append(f"- At least one in the top 10: {(r10 > 0).sum()} ({100 * (r10 > 0).mean():.0f}%)")
out.append(f"- All specific answers in the top 10: {(r10 == 1).sum()} ({100 * (r10 == 1).mean():.0f}%)")
pop_r10 = per_query(R["Popularity"], spec, ["recall@10"])["recall@10"]
out.append(f"- For comparison, popularity puts none in the top 10 for "
           f"{sum(1 for t in spec if pop_r10[t] == 0)} techniques ({100 * np.mean([pop_r10[t] == 0 for t in spec]):.0f}%)\n")

# 3. most missed / most false positives --------------------------------------------
missed, fp, total = collections.Counter(), collections.Counter(), collections.Counter()
for t, rel in spec.items():
    top = R[STACK][t][:10]
    for c in rel:
        total[c] += 1
        if c not in top:
            missed[c] += 1
    for c in top:
        if c not in ds.qrels[t]:
            fp[c] += 1
out.append("## 3. Controls most often missed and most often wrongly suggested\n")
out.append("| Most-missed specific answer | Missed / times it was an answer |\n| --- | --- |")
for c, k in missed.most_common(8):
    out.append(f"| {c} {title[c]} | {k} / {total[c]} |")
out.append("\n| Most frequent false positive in the specific top 10 | Times |\n| --- | --- |")
for c, k in fp.most_common(8):
    out.append(f"| {c} {title[c]} | {k} |")
out.append("")

# 4. what makes a technique hard -----------------------------------------------------
def group_mean(key):
    g = collections.defaultdict(list)
    for t in nd:
        g[key(t)].append(nd[t])
    return {k: (np.mean(x), len(x)) for k, x in g.items()}


out.append("## 4. What makes a technique hard (specific nDCG@10, stacked ranker)\n")
sub = group_mean(lambda t: "sub-technique" if "." in t else "parent technique")
out.append("| Group | Mean nDCG@10 | Techniques |\n| --- | --- | --- |")
for k, (m, n) in sorted(sub.items()):
    out.append(f"| {k} | {m:.3f} | {n} |")
nspec = group_mean(lambda t: "1" if len(spec[t]) == 1 else ("2–3" if len(spec[t]) <= 3 else "4+"))
for k in ["1", "2–3", "4+"]:
    if k in nspec:
        out.append(f"| {k} specific answer(s) | {nspec[k][0]:.3f} | {nspec[k][1]} |")
nmit = group_mean(lambda t: "0–1 mitigations" if len(ds.mitigations.get(t, [])) <= 1 else
                  ("2–3 mitigations" if len(ds.mitigations.get(t, [])) <= 3 else "4+ mitigations"))
for k in ["0–1 mitigations", "2–3 mitigations", "4+ mitigations"]:
    if k in nmit:
        out.append(f"| {k} | {nmit[k][0]:.3f} | {nmit[k][1]} |")
ts = list(nd)
rho_len = spearmanr([len(ds.techniques[t]["description"].split()) for t in ts], [nd[t] for t in ts])
rho_mit = spearmanr([len(ds.mitigations.get(t, [])) for t in ts], [nd[t] for t in ts])
out.append(f"\nSpearman correlation with nDCG@10: description length ρ = {rho_len.correlation:.2f} "
           f"(p = {rho_len.pvalue:.2g}); number of mitigations ρ = {rho_mit.correlation:.2f} (p = {rho_mit.pvalue:.2g}).\n")

# 5. confusable controls -------------------------------------------------------------
fam = lambda c: c.split("-")[0]
same, tot_fp = 0, 0
pairs = collections.Counter()
for t, rel in spec.items():
    top = R[STACK][t][:10]
    miss = [c for c in rel if c not in top]
    for c in top:
        if c in ds.qrels[t]:
            continue
        tot_fp += 1
        hit = [m for m in miss if fam(m) == fam(c)]
        if hit:
            same += 1
            pairs[(c, hit[0])] += 1
out.append("## 5. Confusable controls\n")
out.append(f"{same} of {tot_fp} false positives in the specific top 10 ({100 * same / tot_fp:.0f}%) are in the same "
           "control family as an answer the ranker missed. Most frequent pairs:\n")
out.append("| Suggested (wrong) | Missed (right) | Times |\n| --- | --- | --- |")
for (a, b), k in pairs.most_common(8):
    out.append(f"| {a} {title[a]} | {b} {title[b]} | {k} |")
out.append("")

# 6. possible annotation gaps ----------------------------------------------------------
fam_map = collections.defaultdict(set)
for t in ds.tids:
    fam_map[ds.techniques[t]["parent"]].add(t)
gap, top5_fp, examples = 0, 0, []
for t in spec:
    relatives = {x for x in fam_map[ds.techniques[t]["parent"]] if x != t}
    rel_ctrls = set().union(*[ds.qrels[x] for x in relatives]) if relatives else set()
    for c in R[STACK][t][:5]:
        if c in ds.qrels[t]:
            continue
        top5_fp += 1
        if c in rel_ctrls:
            gap += 1
            if len(examples) < 6:
                examples.append((t, c))
out.append("## 6. Possible gaps in the expert answers\n")
out.append(f"{gap} of {top5_fp} false positives in the specific top 5 ({100 * gap / top5_fp:.0f}%) are controls that experts "
           "mapped to the same technique's parent or a sibling sub-technique, so some 'errors' may be missing answers. "
           "Examples:\n")
out.append("| Technique | Suggested control | Mapped by experts to a relative |\n| --- | --- | --- |")
for t, c in examples:
    rel = sorted(x for x in fam_map[ds.techniques[t]["parent"]] if x != t and c in ds.qrels[x])
    out.append(f"| {t} {ds.techniques[t]['name']} | {c} {title[c]} | {', '.join(rel[:4])} |")

open(OUT, "w").write("\n".join(out) + "\n")
print("\n".join(out))
