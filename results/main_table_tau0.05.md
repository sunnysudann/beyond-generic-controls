| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.2e-51 | 0.841 | 1.8e-50 | 0.464 | 0.692 | 2.8e-26 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3e-43 | 0.825 | 2.6e-42 | 0.440 | 0.656 | 3.5e-24 |
| Mitigation lookup | 0.808 | 5.8e-47 | 0.831 | 6.6e-46 | 0.436 | 0.671 | 6.1e-25 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.7e-29 | 0.800 | 1.2e-28 | 0.418 | 0.641 | 1.3e-23 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.5e-45 | 0.846 | 8.7e-44 | 0.395 | 0.664 | 2.9e-22 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7e-34 | 0.818 | 6e-33 | 0.388 | 0.566 | 8.4e-18 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.2e-15 | 0.768 | 3e-15 | 0.359 | 0.548 | 3.1e-18 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 4.9e-20 | 0.772 | 9.8e-20 | 0.356 | 0.600 | 2.6e-20 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.3e-18 | 0.763 | 5e-20 | 0.294 | 0.521 | 1.5e-10 |
| Ablation: stack without BM25 | 0.732 | 3.9e-15 | 0.758 | 1.8e-15 | 0.289 | 0.485 | 7.4e-11 |
| Ablation: stack without prior | 0.606 | 2.2e-11 | 0.639 | 3.6e-07 | 0.282 | 0.438 | 3.3e-10 |
| Ablation: stack without TF-IDF | 0.731 | 1.6e-14 | 0.756 | 3e-15 | 0.282 | 0.489 | 1.4e-10 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.7e-14 | 0.757 | 2.6e-15 | 0.279 | 0.487 | 3.3e-10 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.9e-17 | 0.761 | 1.5e-18 | 0.278 | 0.502 | 3.3e-10 |
| Ablation: stack without Dense BGE | 0.732 | 2.5e-14 | 0.759 | 1.1e-15 | 0.277 | 0.487 | 8.7e-10 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 8.8e-08 | 0.740 | 1.1e-07 | 0.273 | 0.467 | 3.4e-10 |
| Ablation: stack without Lee et al. | 0.733 | 1.3e-16 | 0.759 | 3.1e-18 | 0.267 | 0.466 | 2.9e-08 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.726 | 0.00051 | 0.240 | 0.431 | 8.5e-06 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.8e-07 | 0.730 | 2.2e-06 | 0.239 | 0.414 | 1.7e-05 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.8e-07 | 0.725 | 3.6e-07 | 0.237 | 0.415 | 2.1e-05 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2e-06 | 0.730 | 3.6e-07 | 0.236 | 0.414 | 2.2e-05 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.1e-63 | 0.473 | 1.7e-40 | 0.230 | 0.442 | 3.6e-06 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.2e-69 | 0.498 | 3.7e-34 | 0.230 | 0.438 | 1.6e-05 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 7.6e-57 | 0.573 | 1.9e-24 | 0.224 | 0.377 | 0.00019 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2.9e-62 | 0.495 | 3.6e-43 | 0.223 | 0.398 | 0.00016 |
| TF-IDF (Q-bridge) | 0.303 | 4.6e-67 | 0.486 | 1.5e-44 | 0.221 | 0.375 | 0.00043 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.2e-70 | 0.540 | 1.9e-24 | 0.220 | 0.395 | 0.00066 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.4e-66 | 0.480 | 2.8e-44 | 0.211 | 0.360 | 0.0014 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.5e-65 | 0.462 | 5.8e-49 | 0.191 | 0.342 | 0.0031 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.716 | 0.037 | 0.191 | 0.377 | 0.0037 |
| BM25 (Q-bridge) | 0.284 | 9.4e-68 | 0.465 | 4.3e-47 | 0.191 | 0.356 | 0.02 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.707 | 0.78 | 0.190 | 0.447 | 1.3e-05 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 8.1e-16 | 0.612 | 2.6e-15 | 0.178 | 0.410 | 0.0058 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.6e-69 | 0.429 | 2.1e-55 | 0.178 | 0.312 | 0.029 |
| Dense MiniLM (Q-bridge) | 0.244 | 1.1e-67 | 0.451 | 4e-49 | 0.173 | 0.392 | 0.029 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.704 | 0.92 | 0.172 | 0.406 | 0.00017 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.706 | 0.8 | 0.166 | 0.422 | 0.041 |
| Dense BGE-base (Q-basic) | 0.234 | 9.7e-70 | 0.409 | 8e-57 | 0.164 | 0.324 | 0.077 |
| Dense E5-base (Q-bridge) | 0.356 | 1.8e-62 | 0.529 | 1.6e-39 | 0.161 | 0.346 | 0.067 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 7.7e-37 | 0.559 | 9.4e-35 | 0.152 | 0.368 | 0.23 |
| TF-IDF (Q-basic) | 0.190 | 8e-72 | 0.410 | 6.4e-59 | 0.147 | 0.293 | 0.84 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.704 | 0.92 | 0.145 | 0.365 | 0.23 |
| BM25 (Q-basic) | 0.198 | 1.5e-71 | 0.402 | 1e-58 | 0.137 | 0.285 | 0.87 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 4.8e-74 | 0.404 | 5.6e-59 | 0.113 | 0.294 | 0.87 |
| Popularity | 0.680 | — | 0.702 | — | 0.110 | 0.439 | — |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.6e-73 | 0.447 | 2e-50 | 0.103 | 0.328 | 0.84 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.7e-74 | 0.394 | 1.5e-60 | 0.093 | 0.239 | 0.52 |
| Random | 0.035 | 1.2e-74 | 0.283 | 3.8e-71 | 0.018 | 0.059 | 7.4e-12 |
