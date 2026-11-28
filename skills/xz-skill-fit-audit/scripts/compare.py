import json,sys
def run(x):
    train=set(x.get("training_ids",[])); hold=set(x.get("holdout_ids",[]))
    rows=[]
    for r in x.get("rules",[]):
        k=r.get("id"); actual=x.get("actual",{})
        status="UNKNOWN" if not k or k not in actual or "expected" not in r else "PASS" if type(actual[k]) is type(r["expected"]) and actual[k]==r["expected"] else "FAIL"
        rows.append({"id":k,"status":status})
    return {"rules":rows,"holdout_overlap":sorted(train&hold),"independent_retest":False,"auto_modified":False}

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
