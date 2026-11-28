import argparse,json,math

def diagnose(data):
    counts=[data.get(k) for k in ("impressions","clicks","engaged")]
    if any(type(x) is not int or x<0 for x in counts):
        return {"status":"INVALID_COUNTS"}
    i,c,e=counts
    if not i>=c>=e or data.get("nested_comparable") is not True:
        return {"status":"INVALID_SCOPE"}
    minimum=data.get("min_denominator",100)
    if type(minimum) is not int or minimum<1: return {"status":"INVALID_MINIMUM"}
    if i<minimum: return {"status":"INSUFFICIENT","ctr":None,"engagement_rate":None}
    ctr=c/i
    engagement=e/c if c>=minimum else None
    baseline=[data.get("baseline_ctr"),data.get("baseline_engagement")]
    if any(type(x) not in (int,float) or not math.isfinite(x) or not 0<x<=1 for x in baseline):
        return {"status":"BASELINE_REQUIRED","ctr":ctr,"engagement_rate":engagement}
    scores=[(ctr/baseline[0],"CTR")]
    if engagement is not None:scores.append((engagement/baseline[1],"ENGAGEMENT"))
    score,stage=min(scores)
    return {"status":"DIAGNOSTIC_ONLY","ctr":ctr,"engagement_rate":engagement,"stage":stage if score<1 else None,"engagement_sample_sufficient":engagement is not None,"experiment":({"CTR":"Change only the original cover design; keep topic and observation window fixed.","ENGAGEMENT":"Change only the original opening explanation; keep other factors fixed."}.get(stage) if score<1 else "Collect another comparable sample.")}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("input");a=p.parse_args()
    with open(a.input,encoding="utf-8-sig") as f:print(json.dumps(diagnose(json.load(f)),ensure_ascii=False,indent=2))
