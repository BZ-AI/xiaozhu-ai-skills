"""Read-only inventory triage for one aggregate row per SKU."""
import argparse, csv, json, math

def triage(rows, days, slow_rate=None, low_days=None):
    if type(days) is not int or days <= 0: raise ValueError("days must be a positive integer")
    if any(x is not None and (not math.isfinite(x) or x < 0) for x in (slow_rate,low_days)): raise ValueError("invalid threshold")
    seen=set(); result=[]
    for row in rows:
        sku=str(row.get("sku","")).strip()
        if not sku or sku in seen: raise ValueError("missing or duplicate SKU; aggregate and reconcile first")
        seen.add(sku)
        item={"sku":sku,"daily_units":None,"stock_days":None,"gross_profit":None,"flags":[]}
        try:
            sales=float(row["units"]); stock=float(row["stock"])
            if not math.isfinite(sales) or not math.isfinite(stock) or sales<0 or stock<0: raise ValueError()
        except (ValueError,TypeError,KeyError):
            item["flags"].append("INVALID_QUANTITY"); result.append(item);continue
        rate=sales/days
        item["daily_units"]=rate
        item["stock_days"]=stock/rate if rate else None
        if rate==0: item["flags"].append("ZERO_SALES")
        if slow_rate is not None and rate<slow_rate and stock>0: item["flags"].append("SLOW_REVIEW")
        if low_days is not None and rate>0 and stock/rate<low_days: item["flags"].append("LOW_STOCK_REVIEW")
        try:
            revenue=float(row["revenue"]); cost=float(row["cost_of_goods_sold"])
            if math.isfinite(revenue) and math.isfinite(cost) and revenue>=0 and cost>=0:
                item["gross_profit"]=revenue-cost
        except (ValueError,TypeError,KeyError): pass
        if item["gross_profit"] is None: item["flags"].append("MARGIN_UNKNOWN")
        result.append(item)
    return sorted(result,key=lambda x:(x["daily_units"] is None,x["daily_units"] or 0,x["sku"]))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("csv");p.add_argument("--days",type=int,required=True);p.add_argument("--slow-rate",type=float);p.add_argument("--low-days",type=float)
    a=p.parse_args()
    with open(a.csv,encoding="utf-8-sig",newline="") as f: print(json.dumps(triage(csv.DictReader(f),a.days,a.slow_rate,a.low_days),ensure_ascii=False,indent=2))
