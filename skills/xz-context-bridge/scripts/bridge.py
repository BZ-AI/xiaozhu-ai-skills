import json,sys
def run(x):
    from pathlib import PurePosixPath
    import re
    allowed=set(x.get("allowed_sources",[]))
    facts={}; pending=[]; rejected=[]
    for r in x.get("records",[]):
        p=r.get("source",""); k=r.get("key",""); v=r.get("value","")
        if not isinstance(p,str) or not p or p.startswith("/") or "\\" in p or ":" in p or ".." in PurePosixPath(p).parts or p not in allowed or any(t.lower().startswith(".env") or t.lower() in {"credentials","secrets","id_rsa"} for t in PurePosixPath(p).parts) or r.get("share_approved") is not True:
            rejected.append("unapproved or sensitive source");continue
        sensitive = re.compile(r"(?i)(api[_ -]?key|password|secret|token)\s*[:=]|-----BEGIN.*PRIVATE KEY|sk-[A-Za-z0-9]{12,}")
        if not isinstance(k,str) or not k.strip() or not isinstance(v,str) or any(sensitive.search(field) for field in (k,v,p)):
            rejected.append("potential secret or invalid field");continue
        if r.get("kind")=="open":pending.append({"key":k,"value":v,"source":p})
        elif r.get("kind")=="fact":facts.setdefault(k,[]).append({"value":v,"source":p})
        else:pending.append({"key":k,"value":v,"source":p,"status":"UNCONFIRMED"})
    conflicts=[k for k,rs in facts.items() if len({a["value"] for a in rs})>1]
    return {"context":facts,"next":pending,"conflicts":conflicts,"rejected_count":len(rejected),"review_required":True}

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
