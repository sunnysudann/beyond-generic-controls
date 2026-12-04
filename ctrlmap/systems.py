"""Scoring systems. Every system returns scores[tid][cid] for the requested tids.

Classical systems here need only numpy/scikit-learn/rank_bm25. Neural systems
live in neural.py (needs torch + sentence-transformers, run on Colab).
"""
from __future__ import annotations

import re

import numpy as np
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

_STOP = set("""the a an of and or to in for on by with as is are be may can that this which from at it
its into such their other any all used use using these those within when where""".split())


def tokenize(text: str) -> list:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in _STOP]


def popularity_scores(ds, train_tids, tids):
    pop = ds.popularity(train_tids)
    return {t: dict(pop) for t in tids}


def random_scores(ds, tids, seed=0):
    rng = np.random.default_rng(seed)
    return {t: dict(zip(ds.cids, rng.random(len(ds.cids)))) for t in tids}


class BM25System:
    def __init__(self, ds, guidance=True):
        self.ds = ds
        self.bm = BM25Okapi([tokenize(ds.control_text(c, guidance)) for c in ds.cids])

    def scores(self, tids, bridge=False):
        out = {}
        for t in tids:
            s = self.bm.get_scores(tokenize(self.ds.query_text(t, bridge)))
            out[t] = dict(zip(self.ds.cids, map(float, s)))
        return out


class TfidfSystem:
    """TF-IDF + cosine, as used for control ranking in SMSI (2026)."""

    def __init__(self, ds, guidance=True):
        self.ds = ds
        self.vec = TfidfVectorizer(stop_words="english", sublinear_tf=True)
        self.D = self.vec.fit_transform([ds.control_text(c, guidance) for c in ds.cids])

    def scores(self, tids, bridge=False):
        Q = self.vec.transform([self.ds.query_text(t, bridge) for t in tids])
        S = cosine_similarity(Q, self.D)
        return {t: dict(zip(self.ds.cids, map(float, S[i]))) for i, t in enumerate(tids)}
