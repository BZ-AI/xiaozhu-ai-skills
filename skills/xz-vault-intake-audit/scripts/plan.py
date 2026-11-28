import json,sys
def run(x):
    from pathlib import PurePosixPath
    import re
    def safe(p):
        if not isinstance(p,str) or not p or p.startswith("/"):return False
        for a in p.split("/"):
            if a in ("",".","..") or re.search(r'[:<>|?*"\\\x00-\x1f]',a) or a.endswith((" ",".")):return False
            stem=a.split(".",1)[0].rstrip(" ").upper()
            if re.fullmatch(r"CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³]",stem):return False
        return True
    occupied={p.casefold() for p in x.get("occupied",[]) if safe(p)}
    planned=[]; groups={}
    for p in x.get("paths",[]):
        row={"source":p,"target":None,"status":"BLOCKED"}
        if not safe(p):row["reason"]="UNSAFE_PATH"
        elif p not in x.get("authorized",[]):row["reason"]="UNAUTHORIZED"
        else:
            dest=x.get("rules",{}).get(PurePosixPath(p).suffix.lower())
            if dest is None:row["status"]="KEEP"
            elif not safe(dest):row["reason"]="UNSAFE_DESTINATION"
            else:
                target=dest+"/"+PurePosixPath(p).name
                row.update(target=target,status="PLAN")
                groups.setdefault(target.casefold(),[]).append(row)
        planned.append(row)
    for k,rs in groups.items():
        if k in occupied or len(rs)>1:
            for r in rs:r.update(status="BLOCKED",reason="COLLISION")
    return {"plan":planned,"reverse":[{"source":r["target"],"target":r["source"]} for r in planned if r["status"]=="PLAN"],"moved":False}

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf-8-sig') as f: print(json.dumps(run(json.load(f)),ensure_ascii=False,indent=2))
