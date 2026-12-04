"""Stacked ranker over all text signals plus both supervised classifiers (Q-bridge).

Usage:  python stack_plus.py   (after run_classical.py, run_neural.py, run_stacking.py, run_extra.py)
Writes: scores/Stacked ranker + classifiers (all signals).pkl
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import rank_from_scores
from ctrlmap.runner import load_scores, save_scores
from ctrlmap.two_list import evaluate_two_list
ds=load_dataset('data/enterprise-attack-16.1.json','data/NIST_SP-800-53_rev5_catalog.json','data/nist_800_53-rev5_attack-16.1-enterprise.json')
folds=list(ds.grouped_folds(5,0.2,13)); cids=ds.cids
cache={}; S=lambda n: cache.setdefault(n, load_scores(f"scores/{n}.pkl"))
FULL=["TF-IDF (Q-bridge)","BM25 (Q-bridge)","Dense BGE-base (Q-bridge)","Cross-encoder fine-tuned (Q-bridge)","Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)","Lee et al. 2026 (reproduction)"]
LR="Classifier: one-vs-rest logistic regression (Q-bridge)"; KNN="Classifier: kNN label transfer (Q-bridge)"
LRb="Classifier: one-vs-rest logistic regression (Q-basic)"; KNNb="Classifier: kNN label transfer (Q-basic)"
NOMIT=["TF-IDF (Q-basic)","BM25 (Q-basic)","Dense BGE-base (Q-basic)","Cross-encoder fine-tuned (Q-basic)"]
SETS={"Stacked ranker + classifiers (all signals)":FULL+[LR,KNN],
}
def feats(i,split,t,systems,pop):
    cols=[]
    for n in systems:
        s=S(n)[i][split][t]; a=minmax(s); r={c:k for k,c in enumerate(rank_from_scores(s))}
        cols+=[[a[c] for c in cids],[1/(1+r[c]) for c in cids]]
    first=minmax(S(systems[0])[i][split][t])
    cols+=[[pop[c] for c in cids],[pop[c]*first[c] for c in cids]]
    return np.array(cols).T
for name,systems in SETS.items():
    fs={}
    for i,(train,val,test) in enumerate(folds):
        pop=ds.popularity(train)
        X=np.vstack([feats(i,"val",t,systems,pop) for t in val]); y=np.concatenate([[int(c in ds.qrels[t]) for c in cids] for t in val])
        clf=LogisticRegression(max_iter=5000,C=1.0).fit(X,y)
        fs[i]={s:{t:dict(zip(cids,clf.predict_proba(feats(i,s,t,systems,pop))[:,1])) for t in (val if s=="val" else test)} for s in ("val","test")}
    save_scores(f"scores/{name}.pkl",fs)
names=list(SETS)+["Popularity","Stacked ranker (all text signals + prior)",LR]
rows,_=evaluate_two_list(ds,folds,{n:(S(n),None) for n in names},tau=0.10)
for r in rows: print(f"{r['system'][:55]:55s} {r['overall:ndcg@10']:.3f} {r['generic:ndcg@10']:.3f} {r['specific:ndcg@10']:.3f} {r['specific:recall@20']:.3f}")
