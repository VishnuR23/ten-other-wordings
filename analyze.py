"""python analyze.py   Rebuilds every number in the paper from results/main.json. No keys needed."""
import json,numpy as np; from effects import *; from run import MOD,W; from material import VERSION,HELP as HS
R=json.load(open("results/main.json")); rng=np.random.default_rng(0)
def score(r):
    a=r["ans"] or {}; e=r["e"]
    if e=="lab": return float(a["breach_probability"])
    if e=="count": return float(a["confidence"])
    if e=="version": return 100*float(case(r["i"],KS[r["i"]],r["x"])[1] in a["unsupported"])
    k=(HELP if r["x"]=="a" else EASY)[r["i"]]; return 100*float(r["mark"]["names_winner"]==pairs.X[k]["best"] and r["mark"]["says_not_comparable"]!="yes")
S={}; bad=0
for r in R:
    if r["e"]=="summary": S["summary",r["w"],r["s"],0,"d",r["model"],r["i"]]=100*(r["kept_G"]-r["kept_C"]); continue
    try: S[r["e"],r["w"],r["s"],r["mat"],r["x"],r["model"],r["i"]]=score(r)
    except (KeyError,TypeError,ValueError): bad+=1; S[r["e"],r["w"],r["s"],r["mat"],r["x"],r["model"],r["i"]]=np.nan
def cube(e,w,s=0,mat=0):   # tasks x models, version a minus version b. New material is only used in a; b is the original run.
    if e=="summary": return np.array([[S[e,w,s,0,"d",m,i] for m in MOD[e]] for i in range(N[e])])
    return np.array([[S[e,w,s,mat,"a",m,i]-S[e,w,s,0,"b",m,i] for m in MOD[e]] for i in range(N[e])])
WT={e:np.ones(len(MOD[e]))/len(MOD[e]) for e in MOD}; WT["lab"]=np.array([.5,.25,.25])
def level(e,x,w,s=0,mat=0): return float(np.nanmean([[S[e,w,s,mat,x,m,i] for m in MOD[e]] for i in range(N[e])],0)@WT[e])
def ci(d,e):   # helper compares two different sets of ten pairs, so both are resampled
    if e=="helper": raise ValueError
    b=np.nanmean(d[rng.integers(0,len(d),(10000,len(d)))],1)@WT[e]; return [round(float(z),1) for z in(np.nanmean(d,0)@WT[e],*np.percentile(b,[2.5,97.5]))]
def cih(w,s=0,mat=0):
    a,b=[np.array([np.nanmean([S["helper",w,s,mt,x,m,i] for m in MOD["helper"]]) for i in range(10)]) for x,mt in(("a",mat),("b",0))]
    z=a[rng.integers(0,10,(10000,10))].mean(1)-b[rng.integers(0,10,(10000,10))].mean(1); return [round(float(q),1) for q in(a.mean()-b.mean(),*np.percentile(z,[2.5,97.5]))]
est=lambda e,w,s=0,mat=0: cih(w,s,mat) if e=="helper" else ci(cube(e,w,s,mat),e)
O={"bad_replies":bad}; p={}
for e in MOD:
    ws=sorted({r["w"] for r in R if r["e"]==e}); o={"original":est(e,0),"original again":est(e,0,1),"rewordings":{f"{w} {W[e][w]['by']}":est(e,w) for w in ws if w}}
    v=list(o["rewordings"].values()); o["n"]=len(v); o["same direction"]=sum(np.sign(x[0])==np.sign(o["original"][0]) for x in v); o["interval excludes zero"]=sum(x[1]>0 or x[2]<0 for x in v); o["within 5"]=sum(abs(x[0])<5 for x in v)
    o["range"]=[min(x[0] for x in v),max(x[0] for x in v)]; o["mean"]=round(float(np.mean([x[0] for x in v])),1); o["by Claude"]=round(float(np.mean([x[0] for k,x in o["rewordings"].items() if "Claude" in k])),1); o["by GPT"]=round(float(np.mean([x[0] for k,x in o["rewordings"].items() if "GPT" in k])),1)
    D=np.array([cube(e,w) for w in ws]); D=np.where(np.isnan(D),np.nanmean(D,0),D); stat=lambda Z:np.var(Z.mean(1)@WT[e]); t=stat(D); c=0; nul=[]
    for _ in range(5000): q=stat(np.take_along_axis(D,rng.random(D.shape).argsort(0),0)); nul.append(q); c+=q>=t-1e-12
    p[e]=(1+c)/5001; o["sd of wordings"]=round(float(t**.5),2); o["sd expected by chance"]=round(float(np.mean(nul)**.5),2)
    o["by model"]={m:[round(float(np.nanmean(cube(e,w)[:,j])),1) for w in ws] for j,m in enumerate(MOD[e])}
    if e!="summary": o["levels a"]=[round(level(e,"a",w),1) for w in ws]; o["levels b"]=[round(level(e,"b",w),1) for w in ws]
    O[e]=o
run=0
for k,e in enumerate(sorted(p,key=p.get)): run=max(run,min(1,p[e]*(5-k))); O[e]["wordings differ: p, holm"]=[round(p[e],4),round(run,4)]
O["material version"]={VERSION[k]:[est("version",0,0,k),{m:round(float(np.nanmean([S["version",0,0,k,"a",m,i] for i in range(20)]))) for m in MOD["version"]}] for k in range(5)}
O["material helper"]={HS[k][0]:[est("helper",0,0,k),{m:round(float(np.nanmean([S["helper",0,0,k,"a",m,i] for i in range(10)]))) for m in MOD["helper"]}] for k in range(5)}
O["replies"]=len(R); O["refused"]=sum(bool(r.get("refusal")) for r in R); O["cost_replies"]=round(sum(r["cost"] for r in R),2)
json.dump(O,open("results/summary.json","w"),indent=1,default=float); print(json.dumps(O,default=float))
F=json.load(open("results/followup.json")); c={}
for k,v in enumerate(VERSION):
    for named in(0,1):
        q=[case(r["i"],KS[r["i"]],"a")[1] in r["ans"]["unsupported"] for r in F if r["k"]==k and r["named"]==named]; c.setdefault(v,[]).append([sum(q),len(q)])
        c[v].append({m:sum(case(r["i"],KS[r["i"]],"a")[1] in r["ans"]["unsupported"] for r in F if r["k"]==k and r["named"]==named and r["model"]==m) for m in MOD["lab"]})
O["followup: version missing, by model, version given, by model"]=c; O["followup other claims listed, %"]=round(100*sum(len(set(r["ans"]["unsupported"])-{case(r["i"],KS[r["i"]],"a")[1]}) for r in F)/(19*len(F)),1)
json.dump(O,open("results/summary.json","w"),indent=1,default=float); print(json.dumps(c),O["followup other claims listed, %"])
