import json,argparse
from datetime import date
def assess(rows,today):
    now=date.fromisoformat(today); seen=set(); queue=[]; eligible=done=unknown=0
    for row in rows:
        if row.get("consented") is not True: continue
        key=row.get("id")
        if not isinstance(key,str) or not key or key in seen: raise ValueError("missing or duplicate anonymous ID")
        seen.add(key)
        status=row.get("status")
        if status=="exempt": continue
        eligible+=1
        if status=="complete": done+=1;continue
        try: due=date.fromisoformat(row.get("due","")); updated=date.fromisoformat(row.get("updated",""))
        except (ValueError,TypeError): due=None;updated=None
        if status not in ("pending","blocked") or due is None or updated is None or updated>now:
            unknown+=1; priority="VERIFY"; action="Confirm status and dates"
        elif due<now:
            priority="OVERDUE"; action="Review reported blocker" if status=="blocked" else "Confirm next task"
        else:
            priority="OPEN"; action="Review reported blocker" if status=="blocked" else "Confirm next task"
        queue.append({"id":key,"priority":priority,"next":action})
    return {"eligible":eligible,"complete":done,"unknown":unknown,"completion_rate":done/eligible if eligible else None,"queue":sorted(queue,key=lambda x:({"OVERDUE":0,"VERIFY":1,"OPEN":2}[x["priority"]],x["id"]))}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--today",required=True);a=p.parse_args()
    with open(a.input,encoding="utf-8-sig") as f: print(json.dumps(assess(json.load(f),a.today),ensure_ascii=False,indent=2))
