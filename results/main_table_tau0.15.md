| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.5e-51 | 0.861 | 2e-50 | 0.551 | 0.786 | 4.2e-41 |
| Mitigation lookup | 0.808 | 6.2e-47 | 0.848 | 2.8e-44 | 0.532 | 0.762 | 2.7e-39 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.7e-45 | 0.866 | 1.6e-44 | 0.531 | 0.751 | 3e-40 |
| Classifier: one-vs-rest logistic regression (mitigation text) | 0.822 | 1.9e-48 | 0.862 | 1e-46 | 0.513 | 0.771 | 5.4e-37 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3.3e-43 | 0.846 | 3e-42 | 0.508 | 0.737 | 4.2e-36 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7.6e-34 | 0.838 | 5.7e-33 | 0.447 | 0.700 | 9.3e-29 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.9e-29 | 0.820 | 4.1e-28 | 0.433 | 0.737 | 7.8e-31 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 5.4e-20 | 0.793 | 5e-20 | 0.380 | 0.664 | 5.5e-23 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.3e-15 | 0.791 | 9.9e-16 | 0.374 | 0.631 | 3e-19 |
| Ablation: stack without BM25 | 0.732 | 4.4e-15 | 0.778 | 2e-15 | 0.346 | 0.613 | 7e-16 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.5e-18 | 0.785 | 2.8e-21 | 0.344 | 0.627 | 9.6e-15 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 4.3e-17 | 0.782 | 2.6e-19 | 0.343 | 0.622 | 8.8e-15 |
| Stacked ranker (all text signals + prior) | 0.731 | 2e-14 | 0.778 | 9.9e-16 | 0.340 | 0.608 | 1.3e-14 |
| Ablation: stack without TF-IDF | 0.731 | 1.9e-14 | 0.777 | 2e-15 | 0.338 | 0.616 | 1.6e-14 |
| Ablation: stack without Dense BGE | 0.732 | 2.9e-14 | 0.781 | 1.3e-16 | 0.336 | 0.611 | 5.1e-14 |
| Ablation: stack without prior | 0.606 | 2.6e-11 | 0.681 | 0.00081 | 0.333 | 0.518 | 2.1e-13 |
| Ablation: stack without Lee et al. | 0.733 | 1.5e-16 | 0.780 | 5e-18 | 0.328 | 0.592 | 2.7e-13 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 9.7e-08 | 0.760 | 9.7e-08 | 0.321 | 0.556 | 5.4e-13 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.744 | 0.0026 | 0.293 | 0.506 | 3.5e-11 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 5.4e-07 | 0.751 | 6.6e-07 | 0.280 | 0.501 | 1.2e-07 |
| Learned ranker (TF-IDF + prior) | 0.702 | 5.3e-07 | 0.745 | 1.5e-07 | 0.278 | 0.496 | 2.1e-07 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2.3e-06 | 0.751 | 2e-07 | 0.276 | 0.503 | 1.4e-07 |
| Stack TF-IDF + BM25 + prior (all training techniques) | 0.705 | 9.7e-08 | 0.748 | 5.7e-08 | 0.269 | 0.482 | 5.2e-06 |
| Stack TF-IDF + BM25 + prior (validation only) | 0.708 | 2.6e-06 | 0.753 | 7.5e-07 | 0.268 | 0.481 | 2.5e-06 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.7e-70 | 0.711 | 1 | 0.251 | 0.445 | 0.019 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 9.1e-16 | 0.648 | 2.9e-11 | 0.247 | 0.486 | 1.7e-06 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.736 | 0.048 | 0.247 | 0.469 | 0.00016 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.726 | 1 | 0.244 | 0.511 | 8.7e-08 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 3.2e-62 | 0.625 | 3.8e-16 | 0.243 | 0.413 | 0.011 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.2e-63 | 0.650 | 8e-10 | 0.237 | 0.403 | 0.046 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.726 | 1 | 0.234 | 0.526 | 2.3e-09 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 8.4e-57 | 0.678 | 4e-05 | 0.229 | 0.421 | 0.068 |
| TF-IDF (Q-bridge) | 0.303 | 5e-67 | 0.633 | 1.1e-13 | 0.223 | 0.400 | 0.2 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.723 | 1 | 0.219 | 0.451 | 0.00045 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.7e-66 | 0.620 | 3.8e-16 | 0.219 | 0.388 | 0.25 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.724 | 1 | 0.218 | 0.505 | 2.7e-05 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 8.3e-37 | 0.610 | 8.8e-25 | 0.212 | 0.422 | 0.016 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.9e-65 | 0.614 | 1.4e-19 | 0.209 | 0.378 | 0.7 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.8e-69 | 0.578 | 3e-30 | 0.198 | 0.358 | 1 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.7e-69 | 0.685 | 0.0038 | 0.192 | 0.357 | 1 |
| BM25 (Q-bridge) | 0.284 | 1e-67 | 0.604 | 3.6e-20 | 0.191 | 0.360 | 1 |
| Dense BGE-base (Q-basic) | 0.234 | 1e-69 | 0.587 | 5.1e-28 | 0.188 | 0.354 | 1 |
| Dense MiniLM (Q-bridge) | 0.244 | 1.2e-67 | 0.636 | 9.9e-16 | 0.178 | 0.364 | 1 |
| Popularity | 0.680 | — | 0.721 | — | 0.169 | 0.497 | — |
| TF-IDF (Q-basic) | 0.190 | 8.6e-72 | 0.571 | 1.1e-32 | 0.160 | 0.334 | 1 |
| Dense E5-base (Q-bridge) | 0.356 | 2e-62 | 0.646 | 1.3e-14 | 0.153 | 0.316 | 0.7 |
| BM25 (Q-basic) | 0.198 | 1.6e-71 | 0.558 | 8.8e-35 | 0.146 | 0.311 | 0.54 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 5.1e-74 | 0.589 | 5.1e-25 | 0.130 | 0.312 | 0.019 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.9e-73 | 0.597 | 2.8e-22 | 0.109 | 0.345 | 4.2e-05 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.8e-74 | 0.568 | 6.5e-33 | 0.103 | 0.258 | 7e-05 |
| Random | 0.035 | 1.2e-74 | 0.491 | 9.9e-53 | 0.027 | 0.089 | 4.7e-25 |
