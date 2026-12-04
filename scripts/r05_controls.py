import sys, numpy as np, pandas as pd
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from amrproj.data import load_tidy, pathogen_counts, inclusion
P=["ECO","KPN","PAE","ACI","SAU","SPN","EFA","EFM"]
t=load_tidy(); inc=inclusion(t); incl=set(inc[inc.included].index)
cnt=pathogen_counts(t)
# alternative weights
nongc=t[t.group!="COMB"]
REF={"ECO":"3GC","KPN":"3GC","PAE":"CARB","ACI":"CARB","SAU":"MRSA","SPN":"PEN","EFA":"VAN","EFM":"VAN"}
piv=nongc.pivot_table(index=["country","year"],columns=["pathogen","group"],values="N")
def wdef(kind):
    if kind=="max": return cnt
    if kind=="min": return nongc.groupby(["country","year","pathogen"]).N.min().unstack().reindex(columns=P).fillna(0)
    if kind=="ref":
        out=pd.DataFrame({p:piv.get((p,REF[p]),pd.Series(0,index=piv.index)) for p in P}).fillna(0); return out
W={k:wdef(k) for k in ["max","min","ref"]}
R=t.set_index(["country","year","pathogen","group"])
def r(c,y,p,g):
    try: x=R.loc[(c,y,p,g)]; return (x.R+.5)/(x.N+1)
    except KeyError: return np.nan
def q(c,y,reg):
    if reg=="R1": return {"ECO":1-r(c,y,"ECO","3GC"),"KPN":1-r(c,y,"KPN","3GC"),"PAE":0,"ACI":0,"SAU":1-r(c,y,"SAU","MRSA"),"SPN":1-r(c,y,"SPN","PEN"),"EFA":0,"EFM":0}
    if reg=="R3": return {"ECO":1-r(c,y,"ECO","CARB"),"KPN":1-r(c,y,"KPN","CARB"),"PAE":1-r(c,y,"PAE","CARB"),"ACI":1-r(c,y,"ACI","CARB"),"SAU":1-r(c,y,"SAU","MRSA"),"SPN":1-r(c,y,"SPN","PEN"),"EFA":0,"EFM":0}
SPEC={"R1":["ECO","KPN","SAU","SPN"],"R3":["ECO","KPN","PAE","ACI","SAU","SPN"]}
def wq(c,y,reg,wk="max",spec=False,drop=()):
    n=W[wk].loc[(c,y)].copy()
    for d in drop: n[d]=0
    if spec: n=n[[p for p in P if p in SPEC[reg]]]
    w=n/n.sum(); qq=q(c,y,reg)
    return w, pd.Series({p:qq[p] for p in w.index})
def kit(c,w1,w2,reg="R1",wk="max",spec=False,drop=(),minyrs=2):
    y1=[y for y in range(w1[0],w1[1]+1) if (c,y) in incl]; y2=[y for y in range(w2[0],w2[1]+1) if (c,y) in incl]
    if len(y1)<minyrs or len(y2)<minyrs: return None
    A=[wq(c,y,reg,wk,spec,drop) for y in y1]; B=[wq(c,y,reg,wk,spec,drop) for y in y2]
    wa=sum(a[0] for a in A)/len(A); qa=sum(a[1] for a in A)/len(A); wb=sum(b[0] for b in B)/len(B); qb=sum(b[1] for b in B)/len(B)
    # pathogen with zero weight -> q nan allowed
    qa=qa.where(~qa.isna(),0) if False else qa
    m=(wa>0)|(wb>0)
    if qa[m].isna().any() or qb[m].isna().any(): return None
    qa=qa.fillna(0); qb=qb.fillna(0)
    mix=(((qa+qb)/2)*(wb-wa)).sum()*100; res=(((wa+wb)/2)*(qb-qa)).sum()*100
    return mix,res
OUTD = {}
def summ(label,**kw):
    rows=[]
    for c in sorted({c for c,_ in incl}):
        o=kit(c,**kw)
        if o: rows.append((c,)+o)
    d=pd.DataFrame(rows,columns=["c","mix","res"])
    OUTD[label] = dict(n=len(d), mix_dominant=int((d.mix.abs() > d.res.abs()).sum()))
    print(f"{label:55s} n={len(d):2d} mix>res={int((d.mix.abs()>d.res.abs()).sum()):2d} med|mix|={d.mix.abs().median():.2f} med|res|={d.res.abs().median():.2f}")
    return d
base=summ("baseline 2012-14 vs 2023-25",w1=(2012,2014),w2=(2023,2025))
summ("2012-13 vs 2024-25",w1=(2012,2013),w2=(2024,2025))
summ("2012 vs 2025 single years",w1=(2012,2012),w2=(2025,2025),minyrs=1)
summ("pre-COVID 2012-14 vs 2017-19",w1=(2012,2014),w2=(2017,2019))
summ("2016-18 vs 2023-25",w1=(2016,2018),w2=(2023,2025))
summ("placebo-ish 2015-16 vs 2018-19",w1=(2015,2016),w2=(2018,2019))
summ("weights=min N across groups",w1=(2012,2014),w2=(2023,2025),wk="min")
summ("weights=fixed reference group",w1=(2012,2014),w2=(2023,2025),wk="ref")
summ("R1 spectrum-restricted",w1=(2012,2014),w2=(2023,2025),spec=True)
summ("R1 excl enterococci",w1=(2012,2014),w2=(2023,2025),drop=("EFA","EFM"))
summ("R1 excl SAU",w1=(2012,2014),w2=(2023,2025),drop=("SAU",))
summ("R3 carbapenem all-pathogen",w1=(2012,2014),w2=(2023,2025),reg="R3")
summ("R3 spectrum",w1=(2012,2014),w2=(2023,2025),reg="R3",spec=True)
print(base.round(2).to_string())

import json as _json
_out = Path(__file__).resolve().parents[1] / "results" / "review_controls"; _out.mkdir(parents=True, exist_ok=True)
(_out / "r05_decomposition_controls.json").write_text(_json.dumps(OUTD, indent=1))
