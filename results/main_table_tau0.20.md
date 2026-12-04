| System | Overall nDCG@10 | p | Generic nDCG@10 | p | Specific nDCG@10 | Specific R@20 | p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ablation: stack without BM25 | 0.732 | 3.6e-15 | 0.794 | 4.3e-14 | 0.419 | 0.643 | 9.9e-17 |
| Ablation: stack without TF-IDF | 0.731 | 1.5e-14 | 0.792 | 2.7e-13 | 0.415 | 0.641 | 4.4e-16 |
| Stacked ranker (all text signals + prior) | 0.731 | 1.6e-14 | 0.793 | 2.7e-14 | 0.412 | 0.634 | 3.4e-15 |
| Ablation: stack without Dense BGE | 0.732 | 2.3e-14 | 0.796 | 6.7e-15 | 0.408 | 0.638 | 1.4e-14 |
| Stacked ranker lean (TF-IDF + fine-tuned bi-encoder + mitigation chain + prior) | 0.736 | 2.1e-18 | 0.800 | 2.3e-19 | 0.407 | 0.658 | 1.9e-13 |
| Ablation: stack without fine-tuned cross-encoder | 0.734 | 3.4e-17 | 0.797 | 2.6e-17 | 0.406 | 0.645 | 6.5e-14 |
| Ablation: stack without Lee et al. | 0.733 | 1.2e-16 | 0.795 | 4.1e-16 | 0.403 | 0.624 | 3.1e-14 |
| Ablation: stack without fine-tuned bi-encoder | 0.716 | 7.9e-08 | 0.775 | 5.3e-07 | 0.387 | 0.598 | 1.5e-12 |
| Ablation: stack without prior | 0.606 | 2e-11 | 0.701 | 0.002 | 0.386 | 0.554 | 4.8e-10 |
| Stacked ranker (TF-IDF + fine-tuned cross-encoder + prior) | 0.703 | 0.00047 | 0.761 | 0.0049 | 0.368 | 0.546 | 2.9e-12 |
| TF-IDF (Q-bridge) + prior mix [overall] | 0.708 | 4.3e-07 | 0.768 | 2.1e-06 | 0.347 | 0.544 | 1.2e-06 |
| Stacked ranker (TF-IDF + prior, trained on validation) | 0.706 | 1.8e-06 | 0.768 | 5.3e-07 | 0.345 | 0.558 | 1.2e-06 |
| Learned ranker (TF-IDF + prior) | 0.702 | 4.3e-07 | 0.762 | 6e-07 | 0.345 | 0.550 | 2e-06 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-bridge) | 0.684 | 0.75 | 0.743 | 1 | 0.337 | 0.553 | 2.9e-11 |
| Cross-encoder fine-tuned + prior mix (Q-bridge) | 0.685 | 0.75 | 0.743 | 1 | 0.322 | 0.573 | 3e-11 |
| Learned ranker (Cross-encoder zero-shot + prior) (Q-basic) | 0.682 | 0.98 | 0.741 | 1 | 0.313 | 0.499 | 1.2e-05 |
| Cross-encoder fine-tuned (Q-bridge) | 0.595 | 7.2e-16 | 0.664 | 4.5e-11 | 0.313 | 0.531 | 0.0092 |
| Cross-encoder fine-tuned + prior mix (Q-basic) | 0.682 | 0.99 | 0.741 | 1 | 0.305 | 0.548 | 2e-05 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-bridge) | 0.341 | 2e-62 | 0.642 | 7.3e-17 | 0.292 | 0.450 | 0.76 |
| Cross-encoder fine-tuned (Q-basic) | 0.539 | 6.1e-37 | 0.632 | 4.2e-24 | 0.288 | 0.463 | 0.51 |
| Fine-tuned bi-encoder ATTACK-BERT (SMSI-style) | 0.223 | 6.4e-70 | 0.727 | 1 | 0.268 | 0.458 | 1 |
| TF-IDF (Q-bridge) + prior mix [balanced] | 0.404 | 5.3e-57 | 0.694 | 1.1e-05 | 0.267 | 0.442 | 1 |
| Popularity | 0.680 | — | 0.738 | — | 0.264 | 0.533 | — |
| RRF(BM25, TF-IDF) (Q-bridge) | 0.304 | 1.8e-66 | 0.638 | 4.7e-17 | 0.260 | 0.414 | 1 |
| TF-IDF (Q-bridge) | 0.303 | 3.4e-67 | 0.652 | 5e-14 | 0.255 | 0.427 | 1 |
| Dense BGE-base (Q-bridge) | 0.302 | 2.6e-65 | 0.641 | 1.2e-17 | 0.244 | 0.420 | 1 |
| BM25 (Q-bridge) | 0.284 | 7.1e-68 | 0.617 | 2.7e-22 | 0.238 | 0.397 | 0.64 |
| Hybrid RRF BM25+TF-IDF+Dense (Q-basic) | 0.242 | 1.3e-69 | 0.603 | 2.4e-30 | 0.229 | 0.381 | 0.33 |
| Lee et al. 2026 (reproduction) | 0.279 | 8.1e-64 | 0.660 | 3.4e-11 | 0.227 | 0.409 | 0.28 |
| Dense ATTACK-BERT (Q-bridge) | 0.237 | 4.8e-69 | 0.701 | 0.0024 | 0.226 | 0.371 | 0.34 |
| Dense BGE-base (Q-basic) | 0.234 | 7.5e-70 | 0.614 | 1.7e-26 | 0.206 | 0.380 | 0.012 |
| Dense E5-base (Q-bridge) | 0.356 | 1.3e-62 | 0.674 | 2.1e-11 | 0.191 | 0.373 | 0.00028 |
| Dense MiniLM (Q-bridge) | 0.244 | 8.6e-68 | 0.652 | 6.7e-16 | 0.184 | 0.359 | 4.2e-05 |
| TF-IDF (Q-basic) | 0.190 | 6.4e-72 | 0.596 | 1.6e-31 | 0.179 | 0.345 | 1.9e-06 |
| BM25 (Q-basic) | 0.198 | 1.2e-71 | 0.578 | 5e-37 | 0.173 | 0.334 | 6.1e-07 |
| Cross-encoder BGE-reranker-base zero-shot (Q-bridge) | 0.164 | 3.8e-74 | 0.612 | 2.3e-23 | 0.135 | 0.329 | 4.6e-12 |
| Cross-encoder BGE-reranker-base zero-shot (Q-basic) | 0.150 | 1.3e-74 | 0.593 | 1.2e-31 | 0.121 | 0.294 | 8e-15 |
| Cross-encoder MiniLM-CE zero-shot (Q-bridge) | 0.164 | 2.9e-73 | 0.622 | 1.4e-21 | 0.115 | 0.345 | 8e-15 |
| Random | 0.035 | 9.5e-75 | 0.525 | 3.8e-49 | 0.028 | 0.090 | 3.9e-34 |
