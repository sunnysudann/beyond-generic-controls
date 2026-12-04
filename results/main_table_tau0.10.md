| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.1e-18 | 0.779 | 1.9e-19 | 0.349 | 0.618 | 8.7e-11 |
| Ablation: stack without BM25 | 0.732 | 3.6e-15 | 0.774 | 4e-15 | 0.346 | 0.607 | 8.5e-11 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.6e-14 | 0.774 | 3e-15 | 0.342 | 0.605 | 4.1e-10 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.4e-17 | 0.777 | 2e-18 | 0.342 | 0.618 | 4.1e-10 |
| Ablation: stack without Dense BGE | 0.732 | 2.3e-14 | 0.775 | 2.9e-15 | 0.342 | 0.610 | 4.5e-10 |
| Ablation: stack without TF-IDF | 0.731 | 1.5e-14 | 0.773 | 2.7e-15 | 0.338 | 0.612 | 4.6e-10 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 7.9e-08 | 0.756 | 7.8e-08 | 0.333 | 0.550 | 4.6e-10 |
| Ablation: stack without prior | 0.606 | 2e-11 | 0.669 | 0.0001 | 0.330 | 0.509 | 2.3e-08 |
| Ablation: stack without Lee et al. | 0.733 | 1.2e-16 | 0.775 | 8.3e-18 | 0.322 | 0.578 | 5.9e-08 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00047 | 0.740 | 0.0015 | 0.306 | 0.507 | 5.9e-08 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.3e-07 | 0.741 | 2.9e-07 | 0.294 | 0.488 | 1.3e-05 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.3e-07 | 0.746 | 1.8e-06 | 0.293 | 0.490 | 2.3e-05 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 1.8e-06 | 0.746 | 4.7e-07 | 0.288 | 0.502 | 4.8e-05 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 6.4e-70 | 0.682 | 0.055 | 0.259 | 0.448 | 0.15 |
| Lee et al. 2026 (reproduction) | 0.279 | 8.1e-64 | 0.614 | 1.1e-16 | 0.251 | 0.441 | 0.12 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.722 | 0.92 | 0.246 | 0.526 | 1.3e-05 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.722 | 0.92 | 0.245 | 0.503 | 0.0013 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 5.3e-57 | 0.651 | 1.1e-08 | 0.244 | 0.431 | 0.17 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2e-62 | 0.589 | 7.1e-23 | 0.244 | 0.426 | 0.15 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 7.2e-16 | 0.638 | 4.8e-12 | 0.241 | 0.479 | 0.019 |
| TF-IDF (Q-bridge) | 0.303 | 3.4e-67 | 0.595 | 3.8e-20 | 0.238 | 0.408 | 0.33 |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 1.8e-66 | 0.587 | 4.1e-22 | 0.225 | 0.399 | 0.84 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.720 | 0.96 | 0.224 | 0.489 | 0.0047 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.719 | 0.95 | 0.221 | 0.435 | 0.08 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 6.1e-37 | 0.591 | 7.6e-29 | 0.210 | 0.408 | 0.73 |
| Dense BGE-base (Q-bridge) | 0.302 | 2.6e-65 | 0.570 | 2.8e-29 | 0.207 | 0.367 | 1 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 4.8e-69 | 0.646 | 5.7e-08 | 0.205 | 0.386 | 1 |
| BM25 (Q-bridge) | 0.284 | 7.1e-68 | 0.573 | 1.8e-25 | 0.197 | 0.366 | 1 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.3e-69 | 0.534 | 2.4e-38 | 0.195 | 0.362 | 1 |
| Popularity | 0.680 | — | 0.717 | — | 0.187 | 0.486 | — |
| Dense MiniLM (Q-bridge) | 0.244 | 8.6e-68 | 0.595 | 4.6e-24 | 0.185 | 0.386 | 1 |
| Dense BGE-base (Q-basic) | 0.234 | 7.5e-70 | 0.535 | 4.5e-39 | 0.184 | 0.342 | 1 |
| TF-IDF (Q-basic) | 0.190 | 6.4e-72 | 0.522 | 8.8e-41 | 0.167 | 0.341 | 0.95 |
| BM25 (Q-basic) | 0.198 | 1.2e-71 | 0.512 | 2e-42 | 0.148 | 0.315 | 0.17 |
| Dense E5-base (Q-bridge) | 0.356 | 1.3e-62 | 0.613 | 1.3e-21 | 0.147 | 0.318 | 0.17 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 3.8e-74 | 0.535 | 5.8e-37 | 0.139 | 0.318 | 0.08 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.3e-74 | 0.513 | 6.8e-43 | 0.111 | 0.254 | 0.00035 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 2.9e-73 | 0.558 | 2.8e-29 | 0.108 | 0.349 | 3e-05 |
| Random | 0.035 | 9.5e-75 | 0.436 | 1e-60 | 0.025 | 0.081 | 7.7e-26 |
