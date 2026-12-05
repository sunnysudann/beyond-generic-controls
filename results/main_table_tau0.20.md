| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.2e-51 | 0.873 | 1e-47 | 0.578 | 0.794 | 5.9e-44 |
| Mitigation lookup | 0.808 | 5.8e-47 | 0.858 | 3e-38 | 0.559 | 0.771 | 1.3e-41 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3e-43 | 0.856 | 7.8e-38 | 0.553 | 0.739 | 1.3e-37 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.5e-45 | 0.873 | 7.2e-39 | 0.552 | 0.750 | 3.8e-36 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7e-34 | 0.849 | 4.5e-28 | 0.524 | 0.710 | 1.9e-35 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.7e-29 | 0.835 | 1.1e-25 | 0.505 | 0.742 | 7e-39 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 4.9e-20 | 0.808 | 1.1e-18 | 0.464 | 0.679 | 1.2e-32 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.2e-15 | 0.805 | 4.7e-14 | 0.456 | 0.663 | 1.4e-27 |
| Ablation: stack without BM25 | 0.732 | 3.9e-15 | 0.794 | 4.7e-14 | 0.419 | 0.643 | 1e-16 |
| Ablation: stack without TF-IDF | 0.731 | 1.6e-14 | 0.792 | 2.8e-13 | 0.415 | 0.641 | 4.5e-16 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.7e-14 | 0.793 | 3e-14 | 0.412 | 0.634 | 3.5e-15 |
| Ablation: stack without Dense BGE | 0.732 | 2.5e-14 | 0.796 | 7.4e-15 | 0.408 | 0.638 | 1.4e-14 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.3e-18 | 0.800 | 2.5e-19 | 0.407 | 0.658 | 2e-13 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.9e-17 | 0.797 | 2.8e-17 | 0.406 | 0.645 | 6.7e-14 |
| Ablation: stack without Lee et al. | 0.733 | 1.3e-16 | 0.795 | 4.5e-16 | 0.403 | 0.624 | 3.2e-14 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 8.8e-08 | 0.775 | 5.7e-07 | 0.387 | 0.598 | 1.6e-12 |
| Ablation: stack without prior | 0.606 | 2.2e-11 | 0.701 | 0.0022 | 0.386 | 0.554 | 5e-10 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.761 | 0.0058 | 0.368 | 0.546 | 3e-12 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.8e-07 | 0.768 | 2.3e-06 | 0.347 | 0.544 | 1.2e-06 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2e-06 | 0.768 | 5.7e-07 | 0.345 | 0.558 | 1.3e-06 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.8e-07 | 0.762 | 6.5e-07 | 0.345 | 0.550 | 2.1e-06 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.743 | 1 | 0.337 | 0.553 | 3e-11 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.753 | 0.091 | 0.324 | 0.516 | 0.00021 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.743 | 1 | 0.322 | 0.573 | 3.2e-11 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.741 | 1 | 0.313 | 0.499 | 1.3e-05 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 8.1e-16 | 0.664 | 4.8e-11 | 0.313 | 0.531 | 0.0092 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.741 | 1 | 0.305 | 0.548 | 2.1e-05 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2.9e-62 | 0.642 | 7.9e-17 | 0.292 | 0.450 | 0.76 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 7.7e-37 | 0.632 | 4.6e-24 | 0.288 | 0.463 | 0.51 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.2e-70 | 0.727 | 1 | 0.268 | 0.458 | 1 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 7.6e-57 | 0.694 | 1.3e-05 | 0.267 | 0.442 | 1 |
| Popularity | 0.680 | — | 0.738 | — | 0.264 | 0.533 | — |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.4e-66 | 0.638 | 5.1e-17 | 0.260 | 0.414 | 1 |
| TF-IDF (Q-bridge) | 0.303 | 4.6e-67 | 0.652 | 5.3e-14 | 0.255 | 0.427 | 1 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.5e-65 | 0.641 | 1.3e-17 | 0.244 | 0.420 | 1 |
| BM25 (Q-bridge) | 0.284 | 9.4e-68 | 0.617 | 3e-22 | 0.238 | 0.397 | 0.64 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.6e-69 | 0.603 | 2.8e-30 | 0.229 | 0.381 | 0.33 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.1e-63 | 0.660 | 3.6e-11 | 0.227 | 0.409 | 0.28 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.2e-69 | 0.701 | 0.0028 | 0.226 | 0.371 | 0.34 |
| Dense BGE-base (Q-basic) | 0.234 | 9.7e-70 | 0.614 | 1.9e-26 | 0.206 | 0.380 | 0.012 |
| Dense E5-base (Q-bridge) | 0.356 | 1.8e-62 | 0.674 | 2.2e-11 | 0.191 | 0.373 | 0.00028 |
| Dense MiniLM (Q-bridge) | 0.244 | 1.1e-67 | 0.652 | 7.3e-16 | 0.184 | 0.359 | 4.5e-05 |
| TF-IDF (Q-basic) | 0.190 | 8e-72 | 0.596 | 1.9e-31 | 0.179 | 0.345 | 2e-06 |
| BM25 (Q-basic) | 0.198 | 1.5e-71 | 0.578 | 5.7e-37 | 0.173 | 0.334 | 6.4e-07 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 4.8e-74 | 0.612 | 2.6e-23 | 0.135 | 0.329 | 4.7e-12 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.7e-74 | 0.593 | 1.4e-31 | 0.121 | 0.294 | 8.2e-15 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.6e-73 | 0.622 | 1.6e-21 | 0.115 | 0.345 | 8.2e-15 |
| Random | 0.035 | 1.2e-74 | 0.525 | 4.7e-49 | 0.028 | 0.090 | 4.2e-34 |
