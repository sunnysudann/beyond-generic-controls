"""Score all neural systems on the same 5 folds and save score files next to the classical ones.

Run run_classical.py first (the hybrid first stage reuses BM25 and TF-IDF scores).

Usage (Colab GPU):   python run_neural.py
Quick code test:     python run_neural.py --tiny      (tiny random local models, CPU, minutes)
Systems already saved in scores/ are skipped unless --force, so a disconnect loses nothing.
"""
import argparse
import os
import time

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
import torch  # noqa: E402

from ctrlmap.data import load_dataset
from ctrlmap.fusion import rrf
from ctrlmap.runner import load_scores, save_scores, score_folds, with_prior, zero_shot
from ctrlmap.two_list import all_test_scores, learned_ranker

ap = argparse.ArgumentParser()
ap.add_argument("--tiny", action="store_true", help="use tiny local models to test the code")
ap.add_argument("--force", action="store_true", help="recompute systems already saved")
ap.add_argument("--bi_epochs", type=int, default=2)
ap.add_argument("--ce_epochs", type=int, default=1)
ap.add_argument("--batch", type=int, default=16)
ap.add_argument("--k", type=int, default=50, help="first-stage depth reranked by cross-encoders")
ap.add_argument("--max_length", type=int, default=512, help="cross-encoder max tokens")
ap.add_argument("--n_hard", type=int, default=20, help="hard negatives per training technique")
ap.add_argument("--bi_max_len", type=int, default=256, help="bi-encoder max tokens when fine-tuning")
args = ap.parse_args()

if args.tiny:
    T = "tiny_models"
    DENSE = {"BGE-base": f"{T}/bi", "E5-base": f"{T}/bi", "ATTACK-BERT": f"{T}/bi", "MiniLM": f"{T}/bi"}
    CE = {"BGE-reranker-base": f"{T}/ce", "MiniLM-CE": f"{T}/ce"}
    SCORES = "scores_tiny"
    args.batch = 8
    args.max_length, args.n_hard = 64, 2
else:
    DENSE = {"BGE-base": "BAAI/bge-base-en-v1.5",          # primary dense model (fixed a priori)
             "E5-base": "intfloat/e5-base-v2",
             "ATTACK-BERT": "basel/ATTACK-BERT",          # security-specific (used by SMSI)
             "MiniLM": "sentence-transformers/all-MiniLM-L6-v2"}  # used by Lee et al.
    CE = {"BGE-reranker-base": "BAAI/bge-reranker-base",  # primary cross-encoder (fixed a priori)
          "MiniLM-CE": "cross-encoder/ms-marco-MiniLM-L-6-v2"}
    SCORES = "scores"
PRIMARY_DENSE, PRIMARY_CE = "BGE-base", "BGE-reranker-base"

print("GPU:", torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
ds = load_dataset("data/enterprise-attack-16.1.json", "data/NIST_SP-800-53_rev5_catalog.json",
                  "data/nist_800_53-rev5_attack-16.1-enterprise.json")
folds = list(ds.grouped_folds(n_folds=5, val_frac=0.2, seed=13))
classical = {n: load_scores(f"scores/{n}.pkl") for n in ["BM25 (Q-bridge)", "TF-IDF (Q-bridge)",
                                                          "BM25 (Q-basic)", "TF-IDF (Q-basic)"]}
os.makedirs(SCORES, exist_ok=True)


def have(name):
    return os.path.exists(f"{SCORES}/{name}.pkl") and not args.force


def put(name, fs):
    save_scores(f"{SCORES}/{name}.pkl", fs)
    print(f"  saved: {name}  ({time.strftime('%H:%M:%S')})", flush=True)


def get(name):
    return load_scores(f"{SCORES}/{name}.pkl")


from ctrlmap.neural import (CrossEncoderReranker, DenseSystem, finetune_biencoder,  # noqa: E402
                            finetune_cross_encoder, free_gpu, lee_et_al_scores)

# 1. Dense zero-shot ----------------------------------------------------------
print("1/6 dense retrieval")
for short, path in DENSE.items():
    variants = [("Q-bridge", True)] + ([("Q-basic", False)] if short == PRIMARY_DENSE else [])
    todo = [(v, b) for v, b in variants if not have(f"Dense {short} ({v})")]
    if not todo:
        continue
    dense = DenseSystem(ds, path, name_for_prefix=path, batch_size=args.batch * 2)
    for v, b in todo:
        put(f"Dense {short} ({v})", score_folds(folds, zero_shot(lambda t, b=b: dense.scores(t, bridge=b))))

dense = None  # release the last dense model's GPU memory
free_gpu()

# 2. Hybrid first stage: RRF of BM25, TF-IDF, primary dense ------------------
print("2/6 hybrid first stage")
for v in ["Q-bridge", "Q-basic"]:
    name = f"Hybrid RRF BM25+TF-IDF+Dense ({v})"
    if have(name):
        continue
    d, b, t = get(f"Dense {PRIMARY_DENSE} ({v})"), classical[f"BM25 ({v})"], classical[f"TF-IDF ({v})"]
    put(name, {i: {s: rrf(b[i][s], t[i][s], d[i][s]) for s in ("val", "test")} for i in d})

# 3. Cross-encoder zero-shot reranking of the hybrid top-k --------------------
print("3/6 cross-encoder zero-shot")
for short, path in CE.items():
    variants = [("Q-bridge", True)] + ([("Q-basic", False)] if short == PRIMARY_CE else [])
    todo = [(v, b) for v, b in variants if not have(f"Cross-encoder {short} zero-shot ({v})")]
    if not todo:
        continue
    ce = CrossEncoderReranker(ds, path, batch_size=args.batch * 4, max_length=args.max_length)
    for v, b in todo:
        first = all_test_scores(get(f"Hybrid RRF BM25+TF-IDF+Dense ({v})"))
        allsc = ce.rerank(first, ds.tids, bridge=b, k=args.k)  # zero-shot: score every technique once
        put(f"Cross-encoder {short} zero-shot ({v})",
            {i: {"val": {t: allsc[t] for t in va}, "test": {t: allsc[t] for t in te}}
             for i, (tr, va, te) in enumerate(folds)})

ce = None  # release the last cross-encoder's GPU memory
free_gpu()

# 4. Fine-tuned models, one per fold ------------------------------------------
print("4/6 fine-tuned bi-encoder (SMSI-style) and cross-encoder")
name = "Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)"
if not have(name):
    fs = {}
    for i, (tr, va, te) in enumerate(folds):
        m = finetune_biencoder(ds, DENSE["ATTACK-BERT"], tr, f"runs/bi_{i}", bridge=False,
                               epochs=args.bi_epochs, batch_size=args.batch, max_seq_length=args.bi_max_len)
        dense = DenseSystem(ds, m, name_for_prefix=DENSE["ATTACK-BERT"])
        fs[i] = {"val": dense.scores(va), "test": dense.scores(te)}
        del m, dense
        free_gpu()
        print(f"  fold {i} done", flush=True)
    put(name, fs)

for v, b in [("Q-bridge", True), ("Q-basic", False)]:
    name = f"Cross-encoder fine-tuned ({v})"
    if have(name):
        continue
    first = all_test_scores(get(f"Hybrid RRF BM25+TF-IDF+Dense ({v})"))
    fs = {}
    for i, (tr, va, te) in enumerate(folds):
        m = finetune_cross_encoder(ds, CE[PRIMARY_CE], tr, first, f"runs/ce_{v}_{i}", bridge=b,
                                   epochs=args.ce_epochs, batch_size=args.batch,
                                   max_length=args.max_length, n_hard=args.n_hard)
        rr = CrossEncoderReranker(ds, m, batch_size=args.batch * 4)
        fs[i] = {"val": rr.rerank(first, va, bridge=b, k=args.k), "test": rr.rerank(first, te, bridge=b, k=args.k)}
        del m, rr
        free_gpu()
        print(f"  {v} fold {i} done", flush=True)
    put(name, fs)

# 5. Lee et al. (2026) reproduction -------------------------------------------
print("5/6 Lee et al. (2026) reproduction")
name = "Lee et al. 2026 (reproduction)"
if not have(name):
    allsc = lee_et_al_scores(ds, DENSE["MiniLM"], ds.tids)
    put(name, {i: {"val": {t: allsc[t] for t in va}, "test": {t: allsc[t] for t in te}}
               for i, (tr, va, te) in enumerate(folds)})

# 6. Text + prior --------------------------------------------------------------
print("6/6 text + prior")
for v in ["Q-bridge", "Q-basic"]:
    name = f"Learned ranker (Cross-encoder zero-shot + prior) ({v})"
    if not have(name):
        text_all = all_test_scores(get(f"Cross-encoder {PRIMARY_CE} zero-shot ({v})"))
        fs = {}
        for i, (tr, va, te) in enumerate(folds):
            rank = learned_ranker(ds, tr, text_all, ds.popularity(tr))
            fs[i] = {"val": rank(va), "test": rank(te)}
        put(name, fs)
    name = f"Cross-encoder fine-tuned + prior mix ({v})"
    if not have(name):
        fs, lams = with_prior(ds, folds, get(f"Cross-encoder fine-tuned ({v})"), objective="overall")
        print(f"  lambdas {v}: {lams}")
        put(name, fs)
print("done")
