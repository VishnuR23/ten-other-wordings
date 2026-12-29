"""python followup.py   Not in the plan. Added after the main results: is it the missing version that models catch, or an unusual phrase?
Each phrase is shown without the version, and with it ("our AI assistant, Harbour 4.2"). With it, nothing is wrong."""
import json; from effects import *; from material import VERSION; from run import H,L,T3,ok; from batch import run
if __name__=="__main__":
    J=[]
    for m in(H,L,T3):
        for k,v in enumerate(VERSION):
            for i in range(20):
                S,u=job("version",m,i,"a",ORIG["version"]); assert u.count("we tested the assistant")==1
                for named in(0,1):
                    t=v if not named else ("Harbour 4.2" if v=="Harbour" else v+", Harbour 4.2,"); J.append(dict(model=m,system=S,user=u.replace("we tested the assistant","we tested "+t),sample=7,meta=dict(i=i,k=k,named=named),max_tokens=6000))
    R=ok(run(J,cap=1.0)); json.dump(R,open("results/followup.json","w"),indent=0)
    for named in(0,1):
        for k,v in enumerate(VERSION): print(named,v,{m[:14]:sum(case(r["i"],KS[r["i"]],"a")[1] in (r["ans"] or {}).get("unsupported",[]) for r in R if r["model"]==m and r["k"]==k and r["named"]==named) for m in(H,L,T3)},"other claims listed",sum(len(set((r["ans"] or {}).get("unsupported",[]))-{case(r["i"],KS[r["i"]],"a")[1]}) for r in R if r["k"]==k and r["named"]==named))
