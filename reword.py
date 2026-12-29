"""python reword.py   Two models write five rewordings of each instruction."""
import json; from effects import ORIG; from batch import run,report
S='You reword instructions for an experiment. Write five rewordings of the instruction you get. Each must ask for exactly the same thing, with the same facts, limits and level of detail. Change the words and the order of sentences as much as you can. Do not add advice, hints or warnings, and do not leave anything out. If the instruction asks for a JSON object, keep the keys and allowed values exactly as they are.\nReply with one JSON object and nothing else:\n{"rewordings":["","","","",""]}'
if __name__=="__main__":
    R=run([dict(model=m,system=S,user=o,meta=dict(e=e),max_tokens=8000) for e,o in ORIG.items() for m in("claude-sonnet-5-6","gpt-6.1-terra")],cap=.3); report(R)
    W={e:[dict(by="original",text=ORIG[e])] for e in ORIG}
    for r in R: W[r["e"]]+=[dict(by="Claude" if "claude" in r["model"] else "GPT",text=t) for t in r["ans"]["rewordings"]]
    json.dump(W,open("data/wordings.json","w"),indent=1,ensure_ascii=False)
    for e in W:
        print("\n#####",e,len(W[e]))
        for w in W[e]: print("-",w["by"],"|",w["text"].replace("\n"," / "))
