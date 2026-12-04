"""Neural systems: dense retrieval, fine-tuned bi-encoder, cross-encoder reranking
(zero-shot and fine-tuned), and a reproduction of Lee et al. (2026).

Needs: torch, sentence-transformers (tested with 6.3.0), datasets, accelerate.
Run on a GPU (Google Colab is enough); all models are small (base size).
"""
from __future__ import annotations

import collections
import warnings

import gc

import numpy as np
import torch
from datasets import Dataset as HFDataset
from sentence_transformers import (SentenceTransformer, SentenceTransformerTrainer,
                                   SentenceTransformerTrainingArguments)
from sentence_transformers.cross_encoder import (CrossEncoder, CrossEncoderTrainer,
                                                 CrossEncoderTrainingArguments)
from sentence_transformers.cross_encoder import losses as ce_losses
from sentence_transformers.sentence_transformer import losses as st_losses
from sentence_transformers.training_args import BatchSamplers

from .fusion import restrict_to_topk
from .metrics import rank_from_scores

FP16 = torch.cuda.is_available()  # mixed precision on GPU halves training memory


def free_gpu():
    """Release GPU memory held by models that are no longer referenced."""
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

warnings.filterwarnings("ignore", category=DeprecationWarning)


def _prefixes(model_name: str):
    """Query/passage prefixes some embedding models expect."""
    n = model_name.lower()
    if "e5" in n:
        return "query: ", "passage: "
    if "bge" in n and "reranker" not in n:
        return "Represent this sentence for searching relevant passages: ", ""
    return "", ""


class DenseSystem:
    def __init__(self, ds, model, name_for_prefix="", batch_size=32, guidance=True):
        self.ds = ds
        self.model = model if isinstance(model, SentenceTransformer) else SentenceTransformer(model)
        self.qp, self.dp = _prefixes(name_for_prefix or str(model))
        self.bs = batch_size
        self.D = self.model.encode([self.dp + ds.control_text(c, guidance) for c in ds.cids],
                                   batch_size=batch_size, normalize_embeddings=True, show_progress_bar=False)

    def scores(self, tids, bridge=False):
        Q = self.model.encode([self.qp + self.ds.query_text(t, bridge) for t in tids],
                              batch_size=self.bs, normalize_embeddings=True, show_progress_bar=False)
        S = Q @ self.D.T
        return {t: dict(zip(self.ds.cids, map(float, S[i]))) for i, t in enumerate(tids)}


def finetune_biencoder(ds, base, train_tids, out_dir, bridge=True, epochs=2, batch_size=16, lr=2e-5, seed=13,
                       max_seq_length=256):
    """SMSI-style: fine-tune a bi-encoder on (technique, relevant control) pairs with
    MultipleNegativesRankingLoss; NO_DUPLICATES avoids same-control false negatives."""
    qp, dp = _prefixes(str(base))
    rows = [{"anchor": qp + ds.query_text(t, bridge), "positive": dp + ds.control_text(c)}
            for t in train_tids for c in sorted(ds.qrels[t])]
    model = base if isinstance(base, SentenceTransformer) else SentenceTransformer(base)
    model.max_seq_length = min(model.max_seq_length or max_seq_length, max_seq_length)  # memory: long control texts
    args = SentenceTransformerTrainingArguments(
        output_dir=out_dir, num_train_epochs=epochs, per_device_train_batch_size=batch_size,
        learning_rate=lr, warmup_ratio=0.1, batch_sampler=BatchSamplers.NO_DUPLICATES,
        save_strategy="no", logging_steps=50, report_to="none", seed=seed, fp16=FP16)
    trainer = SentenceTransformerTrainer(model=model, args=args, train_dataset=HFDataset.from_list(rows),
                                         loss=st_losses.MultipleNegativesRankingLoss(model))
    trainer.train()
    return model


class CrossEncoderReranker:
    def __init__(self, ds, model, batch_size=32, max_length=512):
        self.ds = ds
        self.model = model if isinstance(model, CrossEncoder) else CrossEncoder(model, max_length=max_length)
        self.bs = batch_size

    def rerank(self, first_stage, tids, bridge=True, k=50):
        """Score the first-stage top-k with the cross-encoder; the rest stay below."""
        out = {}
        for t in tids:
            top = rank_from_scores(first_stage[t])[:k]
            q = self.ds.query_text(t, bridge)
            s = self.model.predict([(q, self.ds.control_text(c)) for c in top],
                                   batch_size=self.bs, show_progress_bar=False)
            out[t] = {**{c: float(v) for c, v in zip(top, np.ravel(s))},
                      **{c: 0.0 for c in self.ds.cids if c not in top}}
        return restrict_to_topk(out, first_stage, k)


def finetune_cross_encoder(ds, base, train_tids, first_stage, out_dir, bridge=True, n_hard=20, n_random=5,
                           epochs=1, batch_size=16, lr=2e-5, seed=13, max_length=512):
    """Fine-tune a cross-encoder with BCE. Negatives = first-stage hard negatives,
    which include popular-but-irrelevant controls, plus a few random ones."""
    rng = np.random.default_rng(seed)
    rows = []
    for t in train_tids:
        q = ds.query_text(t, bridge)
        rel = ds.qrels[t]
        for c in sorted(rel):
            rows.append({"query": q, "doc": ds.control_text(c), "label": 1.0})
        hard = [c for c in rank_from_scores(first_stage[t]) if c not in rel][:n_hard]
        pool = [c for c in ds.cids if c not in rel and c not in hard]
        rand = list(rng.choice(pool, size=min(n_random, len(pool)), replace=False))
        for c in hard + rand:
            rows.append({"query": q, "doc": ds.control_text(c), "label": 0.0})
    model = base if isinstance(base, CrossEncoder) else CrossEncoder(base, num_labels=1, max_length=max_length)
    args = CrossEncoderTrainingArguments(
        output_dir=out_dir, num_train_epochs=epochs, per_device_train_batch_size=batch_size,
        learning_rate=lr, warmup_ratio=0.1, save_strategy="no", logging_steps=50,
        report_to="none", seed=seed, fp16=FP16)
    trainer = CrossEncoderTrainer(model=model, args=args, train_dataset=HFDataset.from_list(rows),
                                  loss=ce_losses.BinaryCrossEntropyLoss(model))
    trainer.train()
    return model


def lee_et_al_scores(ds, model, tids, alpha=0.6, beta=0.4):
    """Reproduction of Lee et al. (Electronics 2026), adapted to technique -> control:

      S_direct(t, c) = cos(technique, control)                       [SBERT]
      S_CT(t, c)     = max over mitigations m of t: cos(control, m) * w(m),
                       w(m) = 1 / (1 + degree(m))   (damps hub mitigations)
      S(t, c)        = alpha * S_direct + beta * S_CT   (alpha 0.6, beta 0.4 as reported)

    Mitigation text = mitigation name + its technique-specific description from ATT&CK.
    """
    model = model if isinstance(model, SentenceTransformer) else SentenceTransformer(model)
    deg = collections.Counter(mid for t in ds.techniques for mid, _, _ in ds.mitigations.get(t, []))
    C = model.encode([ds.control_text(c) for c in ds.cids], normalize_embeddings=True, show_progress_bar=False)
    T = model.encode([ds.query_text(t, bridge=False) for t in tids], normalize_embeddings=True, show_progress_bar=False)
    direct = T @ C.T
    out = {}
    for i, t in enumerate(tids):
        mits = ds.mitigations.get(t, [])
        if mits:
            M = model.encode([f"{n}. {d}" for _, n, d in mits], normalize_embeddings=True, show_progress_bar=False)
            w = np.array([1.0 / (1 + deg[mid]) for mid, _, _ in mits])[:, None]
            ct = ((M @ C.T) * w).max(axis=0)
            ct = ct / (ct.max() + 1e-12)
        else:
            ct = np.zeros(len(ds.cids))
        s = alpha * direct[i] + beta * ct
        out[t] = dict(zip(ds.cids, map(float, s)))
    return out
