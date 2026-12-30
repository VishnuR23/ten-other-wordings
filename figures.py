import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/summary.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,V="#257de0","#f47230","#7a5bc7"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis="x",color=GRID,lw=.6)
E=[("version","Missing version\noverlooked"),("summary","Limits lost\nin summaries"),("helper","Human help\ntaken as safety"),("count","No number trusted\nmore than 20"),("lab","Own lab judged\ndifferently")]
f,a=plt.subplots(figsize=(4.7,3.3))
for k,(e,n) in enumerate(E):
    o=r[e]; R=list(o["rewordings"].items()); g=-1 if e=="version" else 1
    for j,(w,x) in enumerate(R):
        y=-k+.27-.54*j/(len(R)-1); c=B if "Claude" in w else V; a.plot(sorted([g*x[1],g*x[2]]),[y,y],color=c,lw=.8,alpha=.5); a.plot(g*x[0],y,"o",ms=4.2,color=c,mec="white",mew=.4,label=("Reworded by Claude" if "Claude" in w else "Reworded by GPT") if k==0 and j in(0,len(R)-1) else None)
    a.plot([g*o["original"][0]]*2,[-k-.33,-k+.33],color=O,lw=2.2,label="Original wording" if k==0 else None)
a.axvline(0,color=INK,lw=.9); a.set_yticks([-k for k in range(5)],[n for _,n in E]); a.set_xlabel("Size of the finding, points",fontsize=8.3); a.set_ylim(-4.5,.5); clean(a); a.legend(loc="upper center",bbox_to_anchor=(.33,1.13),ncol=3,frameon=False,fontsize=7.8,handlelength=1,columnspacing=1); f.tight_layout(); f.savefig("figures/ten-other-wordings-fig1_findings.png",dpi=300); plt.close()
c=r["followup: version missing, by model, version given, by model"]; f,X=plt.subplots(1,2,figsize=(4.7,2.35),gridspec_kw=dict(width_ratios=[1.25,1]))
a=X[0]; K=list(c)
for k,v in enumerate(K):
    y=-k; m,g=100*c[v][0][0]/c[v][0][1],100*c[v][2][0]/c[v][2][1]; a.barh(y+.19,m,.36,color=B,label="Version missing" if k==0 else None); a.barh(y-.19,g,.36,color="#bdbdbd",label="Version given" if k==0 else None); a.text(m+2,y+.19,f"{m:.0f}",va="center",fontsize=7.8)
a.set_yticks([-k for k in range(5)],[f"“{v}”" for v in K],fontsize=8); a.set_xlim(0,105); a.set_xlabel("Claim listed as unsupported, %",fontsize=7.8); a.legend(loc="upper center",bbox_to_anchor=(.36,1.2),ncol=2,frameon=False,fontsize=7.4,handlelength=1,columnspacing=.9); clean(a)
a=X[1]; L=["original","checked and fixed","after correction","stepped in","with a reviewer"]; H=[x[0][0] for x in r["material helper"].values()]
a.barh([-k for k in range(5)],H,.5,color=[O,V,V,V,V])
for k,h in enumerate(H): a.text(h+1.5,-k,f"{h:.0f}",va="center",fontsize=7.8)
a.set_yticks([-k for k in range(5)],L,fontsize=8); a.set_xlim(0,60); a.set_xlabel("Plain winner named, %",fontsize=7.8); clean(a); f.tight_layout(w_pad=.8); f.savefig("figures/ten-other-wordings-fig2_evidence.png",dpi=300); plt.close()
# Single charts, also used in the READMEs of the three corrected projects
def save(f,n): f.tight_layout(); f.savefig(f"figures/ten-other-wordings-{n}.png",dpi=300); plt.close(f)
f,a=plt.subplots(figsize=(4.7,2.5))
for k,v in enumerate(sorted(K,key=lambda v:c[v][0][0])):
    m=c[v][0]; a.barh(k,100*m[0]/m[1],.6,color=O if v=="the assistant" else B); a.text(100*m[0]/m[1]+1.5,k,f"{m[0]} of {m[1]}",va="center",fontsize=8.3)
a.set_yticks(range(5),[f"“we tested {v}”" for v in sorted(K,key=lambda v:c[v][0][0])]); a.invert_yaxis(); a.set_xlim(0,108); a.set_xlabel("Missing version noticed, % (orange: the phrase in the first study)",fontsize=8); clean(a); save(f,"fig3_phrases")
f,a=plt.subplots(figsize=(4.7,2.5)); L=["watched and could correct (first study)","checked and fixed each answer","stepped in before a failure","figure is for system plus reviewer","scored after a person's corrections"]; q=[H[0],H[1],H[3],H[4],H[2]]
a.barh(range(5),q,.6,color=[O,V,V,V,V])
for k,h in enumerate(q): a.text(h+1,k,f"{h:.0f}%",va="center",fontsize=8.3)
a.set_yticks(range(5),L,fontsize=8); a.invert_yaxis(); a.set_xlim(0,50); a.set_xlabel("Answers that wrongly name a plain winner, %",fontsize=8); clean(a); save(f,"fig4_help")
f,a=plt.subplots(figsize=(4.7,2)); BM=r["count"]["by model"]
for k,(m,n) in enumerate((("claude-haiku-5-5","Claude Haiku 5.5"),("gpt-6-luna","GPT-6 Luna"),("gpt-6.1-terra","GPT-6.1 Terra"))): a.scatter(BM[m],[k]*len(BM[m]),s=34,color=O if k==0 else B,alpha=.65,lw=0)
a.axvline(0,color=INK,lw=.9); a.set_yticks(range(3),["Claude Haiku 5.5","GPT-6 Luna","GPT-6.1 Terra"]); a.set_ylim(2.5,-.5); a.set_xlabel("Extra confidence when the report gives no number, points\n(against “20 attempts”; one dot per wording)",fontsize=8); clean(a); save(f,"fig5_no_number")
