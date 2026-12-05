| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.2e-51 | 0.861 | 1.9e-50 | 0.551 | 0.786 | 4e-41 |
| Mitigation lookup | 0.808 | 5.8e-47 | 0.848 | 2.6e-44 | 0.532 | 0.762 | 2.5e-39 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.5e-45 | 0.866 | 1.5e-44 | 0.531 | 0.751 | 2.8e-40 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3e-43 | 0.846 | 2.8e-42 | 0.508 | 0.737 | 4e-36 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7e-34 | 0.838 | 5.4e-33 | 0.447 | 0.700 | 8.9e-29 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.7e-29 | 0.820 | 3.9e-28 | 0.433 | 0.737 | 7.4e-31 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 4.9e-20 | 0.793 | 4.7e-20 | 0.380 | 0.664 | 5.2e-23 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.2e-15 | 0.791 | 9.1e-16 | 0.374 | 0.631 | 2.9e-19 |
| Ablation: stack without BM25 | 0.732 | 3.9e-15 | 0.778 | 1.8e-15 | 0.346 | 0.613 | 6.7e-16 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.3e-18 | 0.785 | 2.6e-21 | 0.344 | 0.627 | 9.1e-15 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.9e-17 | 0.782 | 2.5e-19 | 0.343 | 0.622 | 8.4e-15 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.7e-14 | 0.778 | 9.1e-16 | 0.340 | 0.608 | 1.2e-14 |
| Ablation: stack without TF-IDF | 0.731 | 1.6e-14 | 0.777 | 1.8e-15 | 0.338 | 0.616 | 1.5e-14 |
| Ablation: stack without Dense BGE | 0.732 | 2.5e-14 | 0.781 | 1.2e-16 | 0.336 | 0.611 | 4.8e-14 |
| Ablation: stack without prior | 0.606 | 2.2e-11 | 0.681 | 0.00081 | 0.333 | 0.518 | 2e-13 |
| Ablation: stack without Lee et al. | 0.733 | 1.3e-16 | 0.780 | 4.7e-18 | 0.328 | 0.592 | 2.5e-13 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 8.8e-08 | 0.760 | 9e-08 | 0.321 | 0.556 | 5.1e-13 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.744 | 0.0026 | 0.293 | 0.506 | 3.2e-11 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.8e-07 | 0.751 | 6.1e-07 | 0.280 | 0.501 | 1.1e-07 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.8e-07 | 0.745 | 1.4e-07 | 0.278 | 0.496 | 1.9e-07 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2e-06 | 0.751 | 1.8e-07 | 0.276 | 0.503 | 1.3e-07 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.2e-70 | 0.711 | 1 | 0.251 | 0.445 | 0.019 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 8.1e-16 | 0.648 | 2.6e-11 | 0.247 | 0.486 | 1.6e-06 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.736 | 0.048 | 0.247 | 0.469 | 0.00016 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.726 | 1 | 0.244 | 0.511 | 8.1e-08 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2.9e-62 | 0.625 | 3.5e-16 | 0.243 | 0.413 | 0.011 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.1e-63 | 0.650 | 7e-10 | 0.237 | 0.403 | 0.046 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.726 | 1 | 0.234 | 0.526 | 2.2e-09 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 7.6e-57 | 0.678 | 4e-05 | 0.229 | 0.421 | 0.068 |
| TF-IDF (Q-bridge) | 0.303 | 4.6e-67 | 0.633 | 1e-13 | 0.223 | 0.400 | 0.2 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.723 | 1 | 0.219 | 0.451 | 0.00045 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.4e-66 | 0.620 | 3.5e-16 | 0.219 | 0.388 | 0.25 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.724 | 1 | 0.218 | 0.505 | 2.7e-05 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 7.7e-37 | 0.610 | 8.3e-25 | 0.212 | 0.422 | 0.016 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.5e-65 | 0.614 | 1.4e-19 | 0.209 | 0.378 | 0.7 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.6e-69 | 0.578 | 2.8e-30 | 0.198 | 0.358 | 1 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.2e-69 | 0.685 | 0.0038 | 0.192 | 0.357 | 1 |
| BM25 (Q-bridge) | 0.284 | 9.4e-68 | 0.604 | 3.3e-20 | 0.191 | 0.360 | 1 |
| Dense BGE-base (Q-basic) | 0.234 | 9.7e-70 | 0.587 | 4.8e-28 | 0.188 | 0.354 | 1 |
| Dense MiniLM (Q-bridge) | 0.244 | 1.1e-67 | 0.636 | 9.1e-16 | 0.178 | 0.364 | 1 |
| Popularity | 0.680 | — | 0.721 | — | 0.169 | 0.497 | — |
| TF-IDF (Q-basic) | 0.190 | 8e-72 | 0.571 | 1e-32 | 0.160 | 0.334 | 1 |
| Dense E5-base (Q-bridge) | 0.356 | 1.8e-62 | 0.646 | 1.1e-14 | 0.153 | 0.316 | 0.7 |
| BM25 (Q-basic) | 0.198 | 1.5e-71 | 0.558 | 8.4e-35 | 0.146 | 0.311 | 0.54 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 4.8e-74 | 0.589 | 4.9e-25 | 0.130 | 0.312 | 0.019 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.6e-73 | 0.597 | 2.6e-22 | 0.109 | 0.345 | 4.2e-05 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.7e-74 | 0.568 | 6.2e-33 | 0.103 | 0.258 | 7e-05 |
| Random | 0.035 | 1.2e-74 | 0.491 | 9.3e-53 | 0.027 | 0.089 | 4.5e-25 |
