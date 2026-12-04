| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.1e-18 | 0.763 | 4.3e-20 | 0.294 | 0.521 | 1.5e-10 |
| Ablation: stack without BM25 | 0.732 | 3.6e-15 | 0.758 | 1.5e-15 | 0.289 | 0.485 | 7.2e-11 |
| Ablation: stack without prior | 0.606 | 2e-11 | 0.639 | 3.3e-07 | 0.282 | 0.438 | 3.2e-10 |
| Ablation: stack without TF-IDF | 0.731 | 1.5e-14 | 0.756 | 2.5e-15 | 0.282 | 0.489 | 1.3e-10 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.6e-14 | 0.757 | 2.3e-15 | 0.279 | 0.487 | 3.2e-10 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.4e-17 | 0.761 | 1.3e-18 | 0.278 | 0.502 | 3.2e-10 |
| Ablation: stack without Dense BGE | 0.732 | 2.3e-14 | 0.759 | 9.8e-16 | 0.277 | 0.487 | 8.4e-10 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 7.9e-08 | 0.740 | 9.8e-08 | 0.273 | 0.467 | 3.3e-10 |
| Ablation: stack without Lee et al. | 0.733 | 1.2e-16 | 0.759 | 2.8e-18 | 0.267 | 0.466 | 2.8e-08 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00047 | 0.726 | 0.00042 | 0.240 | 0.431 | 8.2e-06 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.3e-07 | 0.730 | 1.8e-06 | 0.239 | 0.414 | 1.6e-05 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.3e-07 | 0.725 | 3.3e-07 | 0.237 | 0.415 | 2e-05 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 1.8e-06 | 0.730 | 3.3e-07 | 0.236 | 0.414 | 2.1e-05 |
| Lee et al. 2026 (reproduction) | 0.279 | 8.1e-64 | 0.473 | 1.4e-40 | 0.230 | 0.442 | 3.5e-06 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 4.8e-69 | 0.498 | 3e-34 | 0.230 | 0.438 | 1.5e-05 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 5.3e-57 | 0.573 | 1.6e-24 | 0.224 | 0.377 | 0.00018 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2e-62 | 0.495 | 2.9e-43 | 0.223 | 0.398 | 0.00015 |
| TF-IDF (Q-bridge) | 0.303 | 3.4e-67 | 0.486 | 1.2e-44 | 0.221 | 0.375 | 0.00041 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 6.4e-70 | 0.540 | 1.7e-24 | 0.220 | 0.395 | 0.00062 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 1.8e-66 | 0.480 | 2.2e-44 | 0.211 | 0.360 | 0.0013 |
| Dense BGE-base (Q-bridge) | 0.302 | 2.6e-65 | 0.462 | 4.6e-49 | 0.191 | 0.342 | 0.0029 |
| BM25 (Q-bridge) | 0.284 | 7.1e-68 | 0.465 | 3.4e-47 | 0.191 | 0.356 | 0.02 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.707 | 0.78 | 0.190 | 0.447 | 1.2e-05 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 7.2e-16 | 0.612 | 2.3e-15 | 0.178 | 0.410 | 0.0058 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.3e-69 | 0.429 | 1.7e-55 | 0.178 | 0.312 | 0.029 |
| Dense MiniLM (Q-bridge) | 0.244 | 8.6e-68 | 0.451 | 3.1e-49 | 0.173 | 0.392 | 0.029 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.704 | 0.92 | 0.172 | 0.406 | 0.00016 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.706 | 0.8 | 0.166 | 0.422 | 0.041 |
| Dense BGE-base (Q-basic) | 0.234 | 7.5e-70 | 0.409 | 6.3e-57 | 0.164 | 0.324 | 0.077 |
| Dense E5-base (Q-bridge) | 0.356 | 1.3e-62 | 0.529 | 1.3e-39 | 0.161 | 0.346 | 0.067 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 6.1e-37 | 0.559 | 7.7e-35 | 0.152 | 0.368 | 0.23 |
| TF-IDF (Q-basic) | 0.190 | 6.4e-72 | 0.410 | 5.1e-59 | 0.147 | 0.293 | 0.84 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.704 | 0.92 | 0.145 | 0.365 | 0.23 |
| BM25 (Q-basic) | 0.198 | 1.2e-71 | 0.402 | 8e-59 | 0.137 | 0.285 | 0.87 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 3.8e-74 | 0.404 | 4.5e-59 | 0.113 | 0.294 | 0.87 |
| Popularity | 0.680 | — | 0.702 | — | 0.110 | 0.439 | — |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 2.9e-73 | 0.447 | 1.6e-50 | 0.103 | 0.328 | 0.84 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.3e-74 | 0.394 | 1.2e-60 | 0.093 | 0.239 | 0.52 |
| Random | 0.035 | 9.5e-75 | 0.283 | 3.1e-71 | 0.018 | 0.059 | 7.2e-12 |
