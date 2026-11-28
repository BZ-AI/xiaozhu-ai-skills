import json,sys
def run(x):
    groups={}
    for r in x.get("records",[]):
        if r.get("authorized") is not True or r.get("anonymized") is not True:continue
        k=r.get("id")
        if not isinstance(k,str) or not k:continue
        groups.setdefault(k,[]).append(r)
    counts={}; conflicts=[]
    for k,rs in groups.items():
        r=rs[0]; n=r.get("count"); stage=r.get("stage"); category=r.get("category")
        if any(a!=r for a in rs[1:]) or type(n) is not int or n<0 or not isinstance(stage,str) or not isinstance(category,str):conflicts.append(k);continue
        counts[(stage,category)]=counts.get((stage,category),0)+n
    result=[]
    for (stage,cat),n in sorted(counts.items(),key=lambda t:(-t[1],t[0])):
        rule=x.get("rules",{}).get(cat,{})
        known=rule.get("confirmed") is True and isinstance(rule.get("text"),str) and bool(rule["text"].strip())
        result.append({"stage":stage,"category":cat,"count":n,"status":"FAQ_DRAFT" if known else "HUMAN_CONFIRM","draft":rule["text"] if known else None})
    return {"ranked":result,"conflicts":sorted(conflicts),"contacted":False}

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
