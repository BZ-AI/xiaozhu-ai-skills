import json,sys
def audit(x):
    blocked=[]; unknown=[]
    for k in ("domain","repository","deployment","source_directory"):
        a=x.get("expected",{}).get(k); b=x.get("observed",{}).get(k)
        if not a or not b: unknown.append(k)
        elif a!=b: blocked.append(k)
    tests=x.get("tests",[])
    if not tests: unknown.append("tests")
    for t in tests:
        if type(t.get("exit_code")) is int and t["exit_code"]!=0: blocked.append("test_failure")
        elif type(t.get("exit_code")) is not int or not t.get("command") or not t.get("evidence"): unknown.append("test_evidence")
    for k in ("security_review","rollback_verified","approval"):
        if x.get(k) is False: blocked.append(k)
        elif x.get(k) is not True: unknown.append(k)
    if not x.get("rollback_version"): unknown.append("rollback_version")
    return {"status":"BLOCKED" if blocked else "UNKNOWN" if unknown else "PASS","blocked":blocked,"unknown":unknown,"deploy":False}
if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8-sig") as f: print(json.dumps(audit(json.load(f)),indent=2))
