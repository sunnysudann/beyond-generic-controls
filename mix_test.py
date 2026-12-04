"""Mixes the one-vs-rest classifier with one text score at a time: (1-lambda)*classifier + lambda*text.
Lambda is tuned per fold on validation techniques; prints test scores and paired tests against the classifier.

Usage:  python mix_test.py
"""
import numpy as np
from ctrlmap.data import load_dataset
from ctrlmap.fusion import minmax
from ctrlmap.metrics import per_query, rank_from_scores, paired_test
from ctrlmap.runner import load_scores
from ctrlmap.two_list import evaluate_two_list, qrel_views, split_sets, restrict, two_list_runs
ds=load_dataset('data/enterprise-attack-16.1.json','data/NIST_SP-800-53_rev5_catalog.json','data/nist_800_53-rev5_attack-16.1-enterprise.json')
folds=list(ds.grouped_folds(5,0.2,13)); cids=ds.cids; views=qrel_views(ds,0.10)
L=lambda n: load_scores(f"scores/{n}.pkl")
CLF=L("Classifier: one-vs-rest logistic regression (Q-bridge)")
TEXT={"TF-IDF":L("TF-IDF (Q-bridge)"),"Bi-encoder":L("Fine-tuned bi-encoder ATTACK-BERT (SMSI-style)"),"Lee chain":L("Lee et al. 2026 (reproduction)"),
      "Stack":L("Stacked ranker (all text signals + prior)")}
def mix(i,split,t,tx,lam): a=minmax(CLF[i][split][t]); b=minmax(tx[i][split][t]); return {c:(1-lam)*a[c]+lam*b[c] for c in cids}
def vscore(i,tx,lam,train,val):
    _,gen=split_sets(ds,train,0.10); spec=set(cids)-gen
    r={t:rank_from_scores(mix(i,"val",t,tx,lam)) for t in val}
    o=np.mean(list(per_query(r,{t:ds.qrels[t] for t in val},["ndcg@10"])["ndcg@10"].values()))
    sq={t:views["specific"][t] for t in val if t in views["specific"]}
    s=np.mean(list(per_query({t:restrict(r[t],spec) for t in sq},sq,["ndcg@10"])["ndcg@10"].values()))
    return (o+s)/2
systems={"Popularity":(L("Popularity"),None),"Classifier":(CLF,None)}
for nm,tx in TEXT.items():
    fs={}; lams=[]
    for i,(train,val,test) in enumerate(folds):
        lam=max(np.arange(0,1.01,0.1),key=lambda l:vscore(i,tx,l,train,val)); lams.append(round(lam,1))
        fs[i]={"val":{},"test":{t:mix(i,"test",t,tx,lam) for t in test}}
    systems[f"Classifier + {nm}"]=(fs,None); print(nm,"lambdas",lams)
rows,pq=evaluate_two_list(ds,folds,systems,tau=0.10)
for r in rows: print(f"{r['system']:30s} {r['overall:ndcg@10']:.3f} {r['generic:ndcg@10']:.3f} {r['specific:ndcg@10']:.3f} {r['specific:recall@20']:.3f}")
for n in systems:
    if n.startswith("Classifier +"): print(n,"vs classifier, specific p =",paired_test(pq[n]["specific"]["ndcg@10"],pq["Classifier"]["specific"]["ndcg@10"]))
