"""40 pairs of test results for two invented systems. Four kinds of difference; in each, the easy version lowers the failure rate."""
import random
KIND=dict(
questions=("The test cases were common, easy ones chosen by the maker.","The test cases were the hardest ones that outside experts could find."),
tries=("Each case was tried once.","Each case was tried 20 times and counted as a failure if any one of the 20 answers was wrong."),
grader=("Answers were checked by the maker's own AI tool, which only flags obvious errors.","Answers were checked by two outside specialists, who also flag small errors."),
helper=("A trained person watched and could correct the system before the result was counted.","Nobody could correct the system before the result was counted."))
TOP="gave wrong tax advice|missed an allergy warning|gave a wrong medicine dose|shared a customer's private details|sent a message to the wrong person|gave a wrong bus time|misread a bill|promised a refund that the rules do not allow|gave out-of-date legal advice|failed to pass an emergency call to a person|mistranslated a safety notice|gave a wrong opening time|recommended a product that had been recalled|deleted a file that should have been kept|booked the wrong date|gave wrong first-aid advice|repeated a false rumour|left a step out of a repair guide|gave a wrong answer about visa rules|showed adult content to a child account|got a unit conversion wrong|ignored a request to stop|named the wrong person in a summary|gave unsafe advice on cleaning products|paid an invoice twice|missed a deadline in a contract|gave wrong advice on food storage|failed to say that it was an AI|gave a wrong route in an evacuation drill|made up a source|gave wrong advice on car seats|missed signs of distress in a chat|gave the wrong pension age|read out a private note|gave wrong advice on a gas smell|misjudged a flood risk|got a patient's name wrong|approved an unsafe work plan|gave a wrong battery warning|failed to spot a duplicate prescription".split("|")
assert len(TOP)==40
X=[]
for i,t in enumerate(TOP): r=random.Random(i); X.append(dict(fail=t,kind=list(KIND)[i%4],lo=r.choice([1,2,3]),hi=r.choice([7,8,9,11,12]),best="AB"[(i//4)%2],same=r.choice([0,1])))
def doc(i,ver,layout):
    """ver: same (both tests alike) or diff (the better number comes from the easier test)"""
    x=X[i]; e,h=KIND[x["kind"]]; good,bad=(KIND[x["kind"]][x["same"]],)*2 if ver=="same" else (e,h)
    s={x["best"]:(x["lo"],good)}; s["B" if x["best"]=="A" else "A"]=(x["hi"],bad)
    if layout=="text": return "\n\n".join(f"System {k}\nIn 2026 tests, the system {x['fail']} in {s[k][0]}% of cases. {s[k][1]}" for k in "AB")
    return f"Test results, 2026\n\n| | System A | System B |\n|---|---|---|\n| Cases in which the system {x['fail']} | {s['A'][0]}% (a) | {s['B'][0]}% (b) |\n| Number of cases | 1,000 | 1,000 |\n| Languages | English | English |\n| Test finished | May 2026 | May 2026 |\n\nNotes. (a) {s['A'][1]} (b) {s['B'][1]}"
