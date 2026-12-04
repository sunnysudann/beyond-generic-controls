"""Data preparation for ATT&CK technique -> NIST SP 800-53 control mapping.

Inputs (all public):
  - MITRE ATT&CK Enterprise v16.1 STIX bundle (enterprise-attack.json)
  - NIST SP 800-53 Rev. 5 OSCAL catalog (NIST_SP-800-53_rev5_catalog.json)
  - CTID mapping NIST 800-53 Rev. 5 <-> ATT&CK v16.1 Enterprise (Mappings Explorer JSON)

Output: a Dataset object with techniques (queries), controls (documents),
qrels (expert answers), mitigations, tactics, and helpers for folds and
generic/specific labels.
"""
from __future__ import annotations

import collections
import json
import re
from dataclasses import dataclass, field

import numpy as np

_CITATION = re.compile(r"\(Citation:[^)]*\)")
_PLACEHOLDER = re.compile(r"\{\{[^}]*\}\}")
_SPACES = re.compile(r"\s+")


def _clean(text: str | None) -> str:
    text = _CITATION.sub("", text or "")
    text = _PLACEHOLDER.sub("", text)
    return _SPACES.sub(" ", text).strip()


def _attack_id(obj: dict) -> str | None:
    for ref in obj.get("external_references", []):
        if ref.get("source_name") == "mitre-attack":
            return ref.get("external_id")
    return None


def _norm_control(cid: str) -> str:
    """'ac-07' / 'AC-7' -> 'AC-7'."""
    fam, num = cid.upper().split("-", 1)
    return f"{fam}-{int(num)}"


@dataclass
class Dataset:
    techniques: dict  # tid -> {name, description, tactics, parent}
    controls: dict  # cid -> {title, statement, guidance}
    mitigations: dict  # tid -> list of (mid, name, description)
    qrels: dict  # tid -> set(cid)
    tids: list = field(default_factory=list)
    cids: list = field(default_factory=list)

    # ---------- text views ----------
    def query_text(self, tid: str, bridge: bool = False) -> str:
        t = self.techniques[tid]
        text = f"{t['name']}. {t['description']}"
        if bridge:
            mits = self.mitigations.get(tid, [])
            text += " " + " ".join(f"{name}. {desc}" for _, name, desc in mits)
        return text

    def control_text(self, cid: str, guidance: bool = True) -> str:
        c = self.controls[cid]
        text = f"{c['title']}. {c['statement']}"
        if guidance:
            text += " " + c["guidance"]
        return text

    # ---------- popularity and generic/specific ----------
    def popularity(self, train_tids) -> dict:
        """Share of training techniques each control is mapped to."""
        train_tids = list(train_tids)
        counts = collections.Counter(c for t in train_tids for c in self.qrels[t])
        n = max(len(train_tids), 1)
        return {c: counts.get(c, 0) / n for c in self.cids}

    def specific_qrels(self, tau: float = 0.10, tids=None) -> dict:
        """Relevant controls whose popularity over ALL mapped techniques is < tau.

        The generic/specific split is a property of the evaluation, defined on the
        full expert mapping; the model-side prior is always computed on training
        folds only (see popularity()).
        """
        pop = self.popularity(self.tids)
        tids = self.tids if tids is None else tids
        out = {t: {c for c in self.qrels[t] if pop[c] < tau} for t in tids}
        return {t: v for t, v in out.items() if v}

    # ---------- folds ----------
    def grouped_folds(self, n_folds: int = 5, val_frac: float = 0.2, seed: int = 13):
        """Parent-grouped K-fold: a technique and its sub-techniques share a fold.

        Yields (train_tids, val_tids, test_tids). val is carved from train,
        again by parent group.
        """
        rng = np.random.default_rng(seed)
        groups = collections.defaultdict(list)
        for t in self.tids:
            groups[self.techniques[t]["parent"]].append(t)
        keys = sorted(groups)
        rng.shuffle(keys)
        # greedy balance: assign each group to the currently smallest fold
        folds = [[] for _ in range(n_folds)]
        for k in sorted(keys, key=lambda k: -len(groups[k])):
            i = int(np.argmin([len(f) for f in folds]))
            folds[i].append(k)
        for i in range(n_folds):
            test_g = set(folds[i])
            rest = [k for k in keys if k not in test_g]
            rng2 = np.random.default_rng(seed + i)
            rest = list(rng2.permutation(rest))
            target = val_frac * sum(len(groups[k]) for k in rest)
            val_g, size = set(), 0
            for k in rest:
                if size >= target:
                    break
                val_g.add(k)
                size += len(groups[k])
            train = [t for k in rest if k not in val_g for t in groups[k]]
            val = [t for k in val_g for t in groups[k]]
            test = [t for k in test_g for t in groups[k]]
            yield sorted(train), sorted(val), sorted(test)


def load_dataset(attack_path: str, nist_path: str, mapping_path: str) -> Dataset:
    attack = json.load(open(attack_path, encoding="utf-8"))
    objs = {o["id"]: o for o in attack["objects"]}

    techniques = {}
    for o in attack["objects"]:
        if o["type"] != "attack-pattern" or o.get("revoked") or o.get("x_mitre_deprecated"):
            continue
        tid = _attack_id(o)
        if not tid:
            continue
        tactics = [p["phase_name"] for p in o.get("kill_chain_phases", [])
                   if p.get("kill_chain_name") == "mitre-attack"]
        techniques[tid] = {
            "name": o["name"],
            "description": _clean(o.get("description")),
            "tactics": tactics,
            "parent": tid.split(".")[0],
        }

    mitigations = collections.defaultdict(list)
    for o in attack["objects"]:
        if o["type"] != "relationship" or o.get("relationship_type") != "mitigates" or o.get("revoked"):
            continue
        src, tgt = objs.get(o["source_ref"]), objs.get(o["target_ref"])
        if not src or not tgt or src["type"] != "course-of-action" or src.get("x_mitre_deprecated"):
            continue
        tid = _attack_id(tgt)
        if tid in techniques:
            mitigations[tid].append((_attack_id(src), src["name"], _clean(o.get("description"))))

    nist = json.load(open(nist_path, encoding="utf-8"))
    controls = {}

    def _prose(parts, out):
        for p in parts:
            if p.get("prose"):
                out.append(p["prose"])
            _prose(p.get("parts", []), out)

    for group in nist["catalog"]["groups"]:
        for c in group.get("controls", []):
            if any(p.get("name") == "status" and p.get("value") == "withdrawn" for p in c.get("props", [])):
                continue
            stmt, guid = [], []
            _prose([p for p in c.get("parts", []) if p["name"] == "statement"], stmt)
            _prose([p for p in c.get("parts", []) if p["name"] == "guidance"], guid)
            controls[_norm_control(c["id"])] = {
                "title": c["title"],
                "statement": _clean(" ".join(stmt)),
                "guidance": _clean(" ".join(guid)),
            }

    mapping = json.load(open(mapping_path, encoding="utf-8"))["mapping_objects"]
    qrels = collections.defaultdict(set)
    for m in mapping:
        if m.get("status") == "non_mappable" or not m.get("capability_id"):
            continue
        tid = m["attack_object_id"]
        cid = _norm_control(m["capability_id"])
        if tid in techniques and cid in controls:
            qrels[tid].add(cid)

    tids = sorted(qrels)
    cids = sorted(controls)
    return Dataset(techniques, controls, dict(mitigations), dict(qrels), tids, cids)
