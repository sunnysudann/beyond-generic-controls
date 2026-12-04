# Beyond Generic Controls

Code and results for the paper:

> **Beyond Generic Controls: Popularity Bias and Technique-Specific Evaluation in Automated Mapping of MITRE ATT&CK Techniques to NIST SP 800-53 Controls**
> Sunny Sharma (2026). *Under review.*

**Task.** Given a MITRE ATT&CK technique, rank the 300 NIST SP 800-53 Rev. 5 base controls so that the controls experts mapped to it come first. The expert answers are the [CTID NIST 800-53 to ATT&CK mappings](https://center-for-threat-informed-defense.github.io/mappings-explorer/) for ATT&CK v16.1.

**Main finding.** A few controls are mapped to most techniques (SI-4 to 80% of them). A ranking that ignores the technique and lists controls by how often they are mapped scores nDCG@10 = 0.680, above recent text-based methods. We therefore evaluate *generic* and *technique-specific* controls as two separate lists, and propose a stacked ranker that combines text signals with a popularity prior.

## Main results (τ = 10%, nDCG@10)

| System | Overall | Generic list | Specific list | Specific R@20 |
| --- | --- | --- | --- | --- |
| Popularity (no text) | 0.680 | 0.717 | 0.187 | 0.486 |
| TF-IDF (query + mitigations) | 0.303 | 0.595 | 0.238 | 0.408 |
| Lee et al. 2026 (our reproduction) | 0.279 | 0.614 | 0.251 | 0.441 |
| SMSI-style fine-tuned bi-encoder | 0.223 | 0.682 | 0.259 | 0.448 |
| **Stacked ranker (ours)** | **0.731** | **0.774** | **0.342** | **0.605** |

All results, including every system, the ablations, four thresholds, per-tactic scores, paired tests and the error analysis, are in [`results/`](results/).

## Repository layout

| Path | What it does |
| --- | --- |
| `download_data.sh` | Downloads ATT&CK v16.1, NIST SP 800-53 Rev. 5 (OSCAL) and the CTID mapping into `data/` |
| `ctrlmap/data.py` | Queries, documents and expert answers; parent-grouped 5-fold splits |
| `ctrlmap/systems.py` | Random, popularity, TF-IDF, BM25 |
| `ctrlmap/neural.py` | Dense retrieval, fine-tuned bi-encoder, cross-encoders, Lee et al. reproduction |
| `ctrlmap/fusion.py` | Reciprocal rank fusion and prior mixing |
| `ctrlmap/two_list.py` | Generic and specific lists, three-view evaluation |
| `ctrlmap/metrics.py` | nDCG, Recall, MAP, MRR; Wilcoxon signed-rank test with Holm correction |
| `run_classical.py` | Scores the classical systems (CPU, about a minute) |
| `run_neural.py` | Scores the neural systems (GPU; `--tiny` tests the code on CPU) |
| `run_stacking.py` | Stacked rankers, ablations and the lean stack |
| `evaluate_all.py` | Main table for one threshold τ |
| `run_analyses.py` | Trade-off curve, threshold sensitivity, per-tactic results |
| `compare_pairs.py` | Paired tests of one method against its rivals |
| `error_analysis.py` | Error analysis of the stacked ranker |
| `colab_run_all.ipynb` | Runs everything on Google Colab (T4 GPU) |
| `results/` | All result tables reported in the paper |

## How to run

```bash
pip install -r requirements.txt
bash download_data.sh

python run_classical.py
python run_neural.py              # needs a GPU, about 1-2 hours on a Colab T4
python run_stacking.py
for t in 0.05 0.10 0.15 0.20; do python evaluate_all.py --tau $t; done
python run_analyses.py --ranker "Stacked ranker (all text signals + prior)" --tag _stack
python compare_pairs.py --tag _stack
python error_analysis.py
```

Each script writes per-system scores to `scores/` or tables to `results/`. Systems already in `scores/` are skipped, so a run can be resumed.

**Without a GPU.** The score files from our own run are attached to the [v1.0 release](../../releases) as `scores.zip`. Unzip it into `scores/` and run every step after `run_neural.py`. Re-running `run_stacking.py` on these files reproduces our stacked and ablation scores exactly.

## Protocol

- **Folds:** 5 folds grouped by parent technique, so a technique and its sub-techniques are always in the same fold. 20% of each training part is held out as validation. Seed 13.
- **Prior:** control popularity, computed on the training techniques of each fold only.
- **Generic and specific:** a control is generic if experts mapped it to at least τ of all techniques (τ = 10%; also 5%, 15% and 20%).
- **Three views:** overall (full ranking vs all answers), generic list, specific list.
- **Stacked ranker:** logistic regression over each signal's min-max score and 1/(1 + rank), the prior and prior × TF-IDF. It is trained on each fold's validation techniques, whose scores are out-of-sample for every fine-tuned model.
- **Main method:** the full stack was fixed in advance. The lean stack was chosen after the ablation and is reported as a secondary result.
- **Significance:** two-sided Wilcoxon signed-rank test on per-technique scores, Holm-corrected.

## Data and licences

The data is not stored in this repository; `download_data.sh` fetches it from the original sources. MITRE ATT&CK is © The MITRE Corporation and used under its terms of use. NIST SP 800-53 is a U.S. government work. The CTID mappings are published by the Center for Threat-Informed Defense under their own licence. Please cite the original sources if you use them.

The code in this repository is released under the MIT Licence (see `LICENSE`).

## Citation

If you use this code, please cite the paper. A full reference will be added once it is published.

```bibtex
@unpublished{sharma2026beyond,
  author = {Sharma, Sunny},
  title  = {Beyond Generic Controls: Popularity Bias and Technique-Specific Evaluation in Automated Mapping of MITRE ATT\&CK Techniques to NIST SP 800-53 Controls},
  year   = {2026},
  note   = {Under review}
}
```
