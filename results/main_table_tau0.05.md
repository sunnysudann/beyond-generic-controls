| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.5e-51 | 0.841 | 2e-50 | 0.464 | 0.692 | 2.9e-26 |
| Classifier: one-vs-rest logistic regression (mitigation text) | 0.822 | 1.9e-48 | 0.841 | 4.4e-46 | 0.440 | 0.678 | 2.6e-26 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3.3e-43 | 0.825 | 2.8e-42 | 0.440 | 0.656 | 3.7e-24 |
| Mitigation lookup | 0.808 | 6.2e-47 | 0.831 | 7e-46 | 0.436 | 0.671 | 6.4e-25 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.9e-29 | 0.800 | 1.3e-28 | 0.418 | 0.641 | 1.4e-23 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.7e-45 | 0.846 | 9.3e-44 | 0.395 | 0.664 | 3.1e-22 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7.6e-34 | 0.818 | 6.5e-33 | 0.388 | 0.566 | 8.8e-18 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.3e-15 | 0.768 | 3.5e-15 | 0.359 | 0.548 | 3.2e-18 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 5.4e-20 | 0.772 | 1.1e-19 | 0.356 | 0.600 | 2.7e-20 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.5e-18 | 0.763 | 5.5e-20 | 0.294 | 0.521 | 1.6e-10 |
| Ablation: stack without BM25 | 0.732 | 4.4e-15 | 0.758 | 2e-15 | 0.289 | 0.485 | 7.8e-11 |
| Ablation: stack without prior | 0.606 | 2.6e-11 | 0.639 | 4e-07 | 0.282 | 0.438 | 3.5e-10 |
| Ablation: stack without TF-IDF | 0.731 | 1.9e-14 | 0.756 | 3.5e-15 | 0.282 | 0.489 | 1.5e-10 |
| Stacked ranker (all text signals + prior) | 0.731 | 2e-14 | 0.757 | 3e-15 | 0.279 | 0.487 | 3.5e-10 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 4.3e-17 | 0.761 | 1.7e-18 | 0.278 | 0.502 | 3.5e-10 |
| Ablation: stack without Dense BGE | 0.732 | 2.9e-14 | 0.759 | 1.2e-15 | 0.277 | 0.487 | 9.3e-10 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 9.7e-08 | 0.740 | 1.2e-07 | 0.273 | 0.467 | 3.7e-10 |
| Ablation: stack without Lee et al. | 0.733 | 1.5e-16 | 0.759 | 3.5e-18 | 0.267 | 0.466 | 3.1e-08 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.726 | 0.00051 | 0.240 | 0.431 | 9.1e-06 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 5.4e-07 | 0.730 | 2.2e-06 | 0.239 | 0.414 | 1.8e-05 |
| Learned ranker (TF-IDF + prior) | 0.702 | 5.3e-07 | 0.725 | 4e-07 | 0.237 | 0.415 | 2.3e-05 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2.3e-06 | 0.730 | 4e-07 | 0.236 | 0.414 | 2.4e-05 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.2e-63 | 0.473 | 1.8e-40 | 0.230 | 0.442 | 3.8e-06 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.7e-69 | 0.498 | 4e-34 | 0.230 | 0.438 | 1.7e-05 |
| Stack TF-IDF + BM25 + prior (all training techniques) | 0.705 | 9.7e-08 | 0.728 | 2.3e-08 | 0.227 | 0.403 | 0.00012 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 8.4e-57 | 0.573 | 2.1e-24 | 0.224 | 0.377 | 0.0002 |
| Stack TF-IDF + BM25 + prior (validation only) | 0.708 | 2.6e-06 | 0.731 | 1.2e-06 | 0.224 | 0.414 | 0.00023 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 3.2e-62 | 0.495 | 3.8e-43 | 0.223 | 0.398 | 0.00017 |
| TF-IDF (Q-bridge) | 0.303 | 5e-67 | 0.486 | 1.6e-44 | 0.221 | 0.375 | 0.00043 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.7e-70 | 0.540 | 2.1e-24 | 0.220 | 0.395 | 0.00066 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.7e-66 | 0.480 | 3e-44 | 0.211 | 0.360 | 0.0014 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.9e-65 | 0.462 | 6.3e-49 | 0.191 | 0.342 | 0.0031 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.716 | 0.037 | 0.191 | 0.377 | 0.0037 |
| BM25 (Q-bridge) | 0.284 | 1e-67 | 0.465 | 4.7e-47 | 0.191 | 0.356 | 0.02 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.707 | 0.78 | 0.190 | 0.447 | 1.4e-05 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 9.1e-16 | 0.612 | 3e-15 | 0.178 | 0.410 | 0.0058 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.8e-69 | 0.429 | 2.3e-55 | 0.178 | 0.312 | 0.029 |
| Dense MiniLM (Q-bridge) | 0.244 | 1.2e-67 | 0.451 | 4.3e-49 | 0.173 | 0.392 | 0.029 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.704 | 0.92 | 0.172 | 0.406 | 0.00018 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.706 | 0.8 | 0.166 | 0.422 | 0.041 |
| Dense BGE-base (Q-basic) | 0.234 | 1e-69 | 0.409 | 8.6e-57 | 0.164 | 0.324 | 0.077 |
| Dense E5-base (Q-bridge) | 0.356 | 2e-62 | 0.529 | 1.7e-39 | 0.161 | 0.346 | 0.067 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 8.3e-37 | 0.559 | 1e-34 | 0.152 | 0.368 | 0.23 |
| TF-IDF (Q-basic) | 0.190 | 8.6e-72 | 0.410 | 6.9e-59 | 0.147 | 0.293 | 0.84 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.704 | 0.92 | 0.145 | 0.365 | 0.23 |
| BM25 (Q-basic) | 0.198 | 1.6e-71 | 0.402 | 1.1e-58 | 0.137 | 0.285 | 0.87 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 5.1e-74 | 0.404 | 6e-59 | 0.113 | 0.294 | 0.87 |
| Popularity | 0.680 | — | 0.702 | — | 0.110 | 0.439 | — |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.9e-73 | 0.447 | 2.1e-50 | 0.103 | 0.328 | 0.84 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.8e-74 | 0.394 | 1.6e-60 | 0.093 | 0.239 | 0.52 |
| Random | 0.035 | 1.2e-74 | 0.283 | 4.1e-71 | 0.018 | 0.059 | 7.8e-12 |
