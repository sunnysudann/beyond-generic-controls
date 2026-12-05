# Beyond Generic Controls

Code and results for the paper:

> **Beyond Generic Controls: Popularity Bias and Technique-Specific Evaluation in Automated Mapping of MITRE ATT&CK Techniques to NIST SP 800-53 Controls**
> Sunny Sharma (2026). *Under review.*

**Task.** Given a MITRE ATT&CK technique, rank the 300 NIST SP 800-53 Rev. 5 base controls so that the controls experts mapped to it come first. The expert answers are the [CTID NIST 800-53 to ATT&CK mappings](https://center-for-threat-informed-defense.github.io/mappings-explorer/) for ATT&CK v16.1.

**Main findings.**

1. A few controls are mapped to most techniques (SI-4 to 80% of them). A ranking that ignores the technique and lists controls by how often they are mapped scores nDCG@10 = 0.680, above every text-matching method without a prior, including recent published ones.
2. We therefore evaluate *generic* and *technique-specific* controls as two separate lists. On the specific list, popularity drops to 0.187.
3. A **mitigation lookup**, which reads no text and ranks controls by how often they were mapped to training techniques that share the same ATT&CK mitigations, beats every text-matching system (0.573 against 0.342 on the specific list). The experts built the mapping with mitigations as a guide.
4. A text classifier trained on earlier mappings is about as good as the lookup (0.536), and combining the two gives a small further gain (0.595). A classifier that reads only mitigation text does as well as one that also reads the attack description (0.534). Without any mitigation information, the text classifier still beats text matching (0.397 against 0.242).

## Main results (τ = 10%, nDCG@10)

| System | Overall | Generic list | Specific list | Specific R@20 |
| --- | --- | --- | --- | --- |
| Popularity (no text) | 0.680 | 0.717 | 0.187 | 0.486 |
| TF-IDF (query + mitigations) | 0.303 | 0.595 | 0.238 | 0.408 |
| Lee et al. 2026 (our reproduction) | 0.279 | 0.614 | 0.251 | 0.441 |
| SMSI-style fine-tuned bi-encoder | 0.223 | 0.682 | 0.259 | 0.448 |
| Stacked ranker (text signals + prior) | 0.731 | 0.774 | 0.342 | 0.605 |
| One-vs-rest logistic regression (Q-bridge text) | 0.804 | 0.842 | 0.536 | 0.751 |
| Classifier on mitigation IDs (no text) | **0.822** | **0.863** | 0.542 | 0.773 |
| Mitigation lookup (no text, nothing tuned) | 0.808 | 0.845 | 0.573 | 0.776 |
| **Mitigation lookup + text classifier** | 0.818 | 0.857 | **0.595** | **0.800** |

All results, including every system, the ablations, four thresholds, per-tactic scores, paired tests, bootstrap intervals, other fold seeds and the error analyses, are in [`results/`](results/).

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
| `run_extra.py` | Supervised classifiers (one-vs-rest logistic regression, kNN label transfer) and the stack without mitigation text |
| `stack_plus.py` | Stacked ranker over all text signals plus both classifiers |
| `mix_test.py` | Mixes of the classifier with single text scores |
| `run_lookup.py` | Mitigation lookup, classifier on mitigation IDs, and lookup + text classifier |
| `robustness.py` | Bootstrap intervals, training-only generic labels, four more fold seeds |
| `review_checks.py` | Classifier on mitigation text, results by mitigation support, stack trained on all training techniques, propensity-scored nDCG |
| `evaluate_all.py` | Main table for one threshold τ |
| `run_analyses.py` | Trade-off curve, threshold sensitivity, per-tactic results |
| `compare_pairs.py` | Paired tests of one method against its rivals |
| `error_analysis.py` | Error analysis of one system on the specific list (default: the stacked ranker) |
| `colab_run_all.ipynb` | Runs everything on Google Colab (T4 GPU) |
| `results/` | All result tables reported in the paper |

## How to run

```bash
pip install -r requirements.txt
bash download_data.sh

python run_classical.py
python run_neural.py              # needs a GPU, about 1-2 hours on a Colab T4
python run_stacking.py
python run_extra.py
python stack_plus.py
python mix_test.py
python run_lookup.py
for t in 0.05 0.10 0.15 0.20; do python evaluate_all.py --tau $t; done
python run_analyses.py --ranker "Stacked ranker (all text signals + prior)" --tag _stack
python compare_pairs.py --tag _stack
CLF="Classifier: one-vs-rest logistic regression (Q-bridge)"
python run_analyses.py --ranker "$CLF" --tag _clf
python compare_pairs.py --method "$CLF" --tag _clf --rivals "Popularity" \
  "Stacked ranker (all text signals + prior)" "Stacked ranker + classifiers (all signals)" \
  "Classifier: kNN label transfer (Q-bridge)" "Classifier: one-vs-rest logistic regression (Q-basic)" \
  "Lee et al. 2026 (reproduction)" "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)" \
  "Learned ranker (TF-IDF + prior)" "TF-IDF (Q-bridge)"
python error_analysis.py
python error_analysis.py "$CLF" results/error_analysis_classifier.md
BEST="Mitigation lookup + classifier (tuned mix)"
python run_analyses.py --text "Mitigation lookup" --ranker "$BEST" --tag _best
python compare_pairs.py --method "$BEST" --tag _best --rivals "Mitigation lookup" \
  "Classifier: one-vs-rest logistic regression (mitigation IDs)" "$CLF" \
  "Classifier: one-vs-rest logistic regression (Q-basic)" "Stacked ranker (all text signals + prior)" \
  "Lee et al. 2026 (reproduction)" "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)" "TF-IDF (Q-bridge)" "Popularity"
python compare_pairs.py --method "Mitigation lookup" --tag _lookup --rivals "$CLF" \
  "Classifier: one-vs-rest logistic regression (mitigation IDs)" "Stacked ranker (all text signals + prior)" "Popularity"
python compare_pairs.py --method "Classifier: one-vs-rest logistic regression (Q-basic)" --tag _qbasic --rivals \
  "Stacked ranker without mitigation text (Q-basic signals + prior)" "Popularity" "TF-IDF (Q-basic)"
python error_analysis.py "$BEST" results/error_analysis_best.md
python error_analysis.py "Mitigation lookup" results/error_analysis_lookup.md
python robustness.py
python review_checks.py
```

Each script writes per-system scores to `scores/` or tables to `results/`. Systems already in `scores/` are skipped, so a run can be resumed.

**Without a GPU.** The classical systems run on a CPU in about a minute. The neural systems need a GPU; the free Colab T4 is enough, and `colab_run_all.ipynb` runs the neural part there. The classifiers, the lookup and every later step run on a CPU; `robustness.py` takes about 15 minutes.

## Protocol

- **Folds:** 5 folds grouped by parent technique, so a technique and its sub-techniques are always in the same fold. 20% of each training part is held out as validation. Seed 13.
- **Prior:** control popularity, computed on the training techniques of each fold only.
- **Generic and specific:** a control is generic if experts mapped it to at least τ of all techniques (τ = 10%; also 5%, 15% and 20%).
- **Three views:** overall (full ranking vs all answers), generic list, specific list.
- **Stacked ranker:** logistic regression over each signal's min-max score and 1/(1 + rank), the prior and prior × TF-IDF. It is trained on each fold's validation techniques, whose scores are out-of-sample for every fine-tuned model.
- **Classifiers:** trained on each fold's training techniques. C (0.1 to 10000) and k (1 to 160) are chosen on the fold's validation techniques by the mean of overall and specific nDCG@10.
- **Mitigation lookup:** counts from training techniques only; a test technique's own mitigation list (part of ATT&CK) is used, never its expert controls. The lookup + text classifier weight is chosen per fold on validation techniques.
- **Stack:** the full stack was fixed in advance. The lean stack was chosen after the ablation and is reported as a secondary result.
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
