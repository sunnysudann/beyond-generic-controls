| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mitigation lookup + classifier (tuned mix) | 0.818 | 2.2e-51 | 0.857 | 2.8e-50 | 0.595 | 0.800 | 1.5e-40 |
| Mitigation lookup | 0.808 | 5.8e-47 | 0.845 | 1.5e-43 | 0.573 | 0.776 | 5.8e-39 |
| Classifier: one-vs-rest logistic regression (mitigation IDs) | 0.822 | 2.5e-45 | 0.863 | 1.2e-44 | 0.542 | 0.773 | 1.8e-38 |
| Classifier: one-vs-rest logistic regression (Q-bridge) | 0.804 | 3e-43 | 0.842 | 4e-42 | 0.536 | 0.751 | 2e-33 |
| Classifier: kNN label transfer (Q-bridge) | 0.775 | 2.7e-29 | 0.817 | 3.3e-28 | 0.474 | 0.750 | 1.6e-27 |
| Stacked ranker + classifiers (all signals) | 0.796 | 7e-34 | 0.836 | 3.1e-33 | 0.463 | 0.690 | 1.4e-22 |
| Classifier: one-vs-rest logistic regression (Q-basic) | 0.751 | 4.9e-20 | 0.789 | 1.7e-19 | 0.397 | 0.678 | 1.1e-19 |
| Classifier: kNN label transfer (Q-basic) | 0.746 | 1.2e-15 | 0.786 | 2.1e-15 | 0.397 | 0.640 | 1.4e-15 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.3e-18 | 0.779 | 2e-19 | 0.349 | 0.618 | 8.9e-11 |
| Ablation: stack without BM25 | 0.732 | 3.9e-15 | 0.774 | 4.2e-15 | 0.346 | 0.607 | 8.7e-11 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.7e-14 | 0.774 | 3.2e-15 | 0.342 | 0.605 | 4.2e-10 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.9e-17 | 0.777 | 2.2e-18 | 0.342 | 0.618 | 4.2e-10 |
| Ablation: stack without Dense BGE | 0.732 | 2.5e-14 | 0.775 | 3.1e-15 | 0.342 | 0.610 | 4.7e-10 |
| Ablation: stack without TF-IDF | 0.731 | 1.6e-14 | 0.773 | 2.8e-15 | 0.338 | 0.612 | 4.7e-10 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 8.8e-08 | 0.756 | 8.5e-08 | 0.333 | 0.550 | 4.7e-10 |
| Ablation: stack without prior | 0.606 | 2.2e-11 | 0.669 | 0.00012 | 0.330 | 0.509 | 2.4e-08 |
| Ablation: stack without Lee et al. | 0.733 | 1.3e-16 | 0.775 | 9.1e-18 | 0.322 | 0.578 | 6.1e-08 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00057 | 0.740 | 0.0017 | 0.306 | 0.507 | 6.1e-08 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.8e-07 | 0.741 | 3.1e-07 | 0.294 | 0.488 | 1.4e-05 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.8e-07 | 0.746 | 2e-06 | 0.293 | 0.490 | 2.4e-05 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 2e-06 | 0.746 | 5.2e-07 | 0.288 | 0.502 | 5e-05 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 8.2e-70 | 0.682 | 0.055 | 0.259 | 0.448 | 0.15 |
| Lee et al. 2026 (reproduction) | 0.279 | 1.1e-63 | 0.614 | 1.3e-16 | 0.251 | 0.441 | 0.12 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.722 | 0.92 | 0.246 | 0.526 | 1.4e-05 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.722 | 0.92 | 0.245 | 0.503 | 0.0013 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 7.6e-57 | 0.651 | 1.2e-08 | 0.244 | 0.431 | 0.17 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2.9e-62 | 0.589 | 7.9e-23 | 0.244 | 0.426 | 0.15 |
| Stacked ranker without mitigation text (Q-basic signals + prior) | 0.693 | 0.043 | 0.732 | 0.044 | 0.242 | 0.469 | 0.054 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 8.1e-16 | 0.638 | 5.1e-12 | 0.241 | 0.479 | 0.02 |
| TF-IDF (Q-bridge) | 0.303 | 4.6e-67 | 0.595 | 4.3e-20 | 0.238 | 0.408 | 0.33 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 2.4e-66 | 0.587 | 4.6e-22 | 0.225 | 0.399 | 0.84 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.720 | 0.96 | 0.224 | 0.489 | 0.005 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.719 | 0.95 | 0.221 | 0.435 | 0.08 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 7.7e-37 | 0.591 | 8.6e-29 | 0.210 | 0.408 | 0.73 |
| Dense BGE-base (Q-bridge) | 0.302 | 3.5e-65 | 0.570 | 3.2e-29 | 0.207 | 0.367 | 1 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 6.2e-69 | 0.646 | 6.1e-08 | 0.205 | 0.386 | 1 |
| BM25 (Q-bridge) | 0.284 | 9.4e-68 | 0.573 | 2e-25 | 0.197 | 0.366 | 1 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.6e-69 | 0.534 | 2.8e-38 | 0.195 | 0.362 | 1 |
| Popularity | 0.680 | — | 0.717 | — | 0.187 | 0.486 | — |
| Dense MiniLM (Q-bridge) | 0.244 | 1.1e-67 | 0.595 | 5.1e-24 | 0.185 | 0.386 | 1 |
| Dense BGE-base (Q-basic) | 0.234 | 9.7e-70 | 0.535 | 5.1e-39 | 0.184 | 0.342 | 1 |
| TF-IDF (Q-basic) | 0.190 | 8e-72 | 0.522 | 1e-40 | 0.167 | 0.341 | 0.95 |
| BM25 (Q-basic) | 0.198 | 1.5e-71 | 0.512 | 2.4e-42 | 0.148 | 0.315 | 0.17 |
| Dense E5-base (Q-bridge) | 0.356 | 1.8e-62 | 0.613 | 1.4e-21 | 0.147 | 0.318 | 0.17 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 4.8e-74 | 0.535 | 6.7e-37 | 0.139 | 0.318 | 0.08 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.7e-74 | 0.513 | 7.9e-43 | 0.111 | 0.254 | 0.00037 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 3.6e-73 | 0.558 | 3.2e-29 | 0.108 | 0.349 | 3.2e-05 |
| Random | 0.035 | 1.2e-74 | 0.436 | 1.2e-60 | 0.025 | 0.081 | 8.5e-26 |
