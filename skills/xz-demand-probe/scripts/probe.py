import json,sys
def run(x):
    evidence=[]; payments=0; counter=0; conflicts=0
    groups={}
    for e in x.get("evidence",[]):
        if not isinstance(e,dict):
            evidence.append({"id":None,"status":"UNKNOWN"});continue
        k=e.get("id")
        if not isinstance(k,str) or not k.strip():
            evidence.append({"id":k,"status":"UNKNOWN"});continue
        groups.setdefault(k,[]).append(e)
    for k,rs in groups.items():
        e=rs[0]
        if any(r!=e for r in rs[1:]):
            conflicts+=1;evidence.append({"id":k,"status":"CONFLICT"});continue
        if not e.get("date") or not e.get("reference") or e.get("verified_by_user") is not True:
            evidence.append({"id":k,"status":"UNKNOWN"});continue
        kind=e.get("kind")
        if kind=="payment" and e.get("received") is True and type(e.get("amount")) in (int,float) and e["amount"]>0:payments+=1
        if kind=="counterexample":counter+=1
        evidence.append({"id":k,"status":"USER_ATTESTED","kind":kind})
    valid=bool(x.get("audience") and x.get("task") and x.get("deliverable") and x.get("success_rule") and x.get("failure_rule"))
    return {"status":"HOLD" if counter or conflicts else "EXPERIMENT_DEFINED" if valid else "NEEDS_INPUT","evidence":evidence,"attested_payments":payments,"counterexamples":counter,"market_verified":False,"next":"Review evidence and run the defined experiment; no automatic outreach or payment."}

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
