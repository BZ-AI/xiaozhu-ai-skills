"""Local, read-only inbox queue; never sends or executes tasks."""
import argparse,json
from datetime import date

def route(items, today):
    now=date.fromisoformat(today); grouped={}
    for item in items:
        key=str(item.get("id","")).strip()
        if not key: raise ValueError("missing task id")
        grouped.setdefault(key,[]).append(item)
    out=[]
    for key, group in grouped.items():
        item=group[0]; reasons=[]; due=None
        if any(i!=item for i in group[1:]):
            out.append({"id":key,"queue":"NEEDS_EVIDENCE","due":None,"reasons":["CONFLICTING_DUPLICATES"]});continue
        try: due=date.fromisoformat(item.get("due",""))
        except (ValueError,TypeError): reasons.append("UNKNOWN_DUE")
        kind=item.get("kind"); decision=item.get("requires_decision")
        if kind in {"payment","delete","publish","send","permission_change"} or decision is True:
            queue="HUMAN_DECISION"
        elif kind=="summarize" and decision is False:
            queue="PREPARE_SUMMARY"
        elif kind=="archive" and decision is False:
            queue="ARCHIVE_PROPOSAL"
        else:
            queue="NEEDS_EVIDENCE";reasons.append("UNCONFIRMED_ACTION")
        if due and due<=now: reasons.append("DUE_OR_OVERDUE")
        out.append({"id":key,"queue":queue,"due":due.isoformat() if due else None,"reasons":reasons})
    return sorted(out,key=lambda x:(x["queue"]!="HUMAN_DECISION",x["due"] is None,x["due"] or "",x["id"]))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("json");p.add_argument("--today",required=True);a=p.parse_args()
    with open(a.json,encoding="utf-8-sig") as f: print(json.dumps(route(json.load(f),a.today),ensure_ascii=False,indent=2))
