#!/usr/bin/env python3
"""Offline descriptive statistics for earthquake event catalogs."""
import argparse,csv,json,math,sys
from datetime import datetime
from pathlib import Path

def summarize(rows):
    events=[]; issues=[]
    for line,row in enumerate(rows,2):
        try:
            stamp=(row["time"] or "").replace("Z","+00:00")
            when=datetime.fromisoformat(stamp)
            lat=float(row["latitude"]); lon=float(row["longitude"])
            depth=float(row["depth_km"]); mag=float(row["magnitude"])
            if not all(math.isfinite(x) for x in (lat,lon,depth,mag)): raise ValueError("non-finite number")
            if not -90<=lat<=90 or not -180<=lon<=180 or depth<0 or not -2<=mag<=10: raise ValueError("value outside accepted range")
            events.append({"time":when.isoformat(),"latitude":lat,"longitude":lon,"depth_km":depth,"magnitude":mag})
        except (KeyError,TypeError,ValueError) as exc:
            issues.append(f"row {line}: {exc}")
    if not events:
        return {"count":0,"valid":False,"issues":issues+["no valid events"]}
    mags=[e["magnitude"] for e in events]; depths=[e["depth_km"] for e in events]
    bins={"<2":0,"2-3":0,"3-4":0,"4-5":0,"5-6":0,"6+":0}
    for m in mags:
        key="<2" if m<2 else "6+" if m>=6 else f"{int(m)}-{int(m)+1}"
        bins[key]+=1
    largest=sorted(events,key=lambda e:e["magnitude"],reverse=True)[:5]
    return {"count":len(events),"valid":not issues,"magnitude":{"min":min(mags),"max":max(mags),"mean":sum(mags)/len(mags)},"depth_km":{"min":min(depths),"max":max(depths),"mean":sum(depths)/len(depths)},"magnitude_bins":bins,"largest_events":largest,"issues":issues}

def self_test():
    rows=[{"time":"2026-01-01T00:00:00Z","latitude":"10","longitude":"20","depth_km":"5","magnitude":"3.2"},{"time":"2026-01-02T00:00:00Z","latitude":"-5","longitude":"30","depth_km":"12","magnitude":"6.1"}]
    result=summarize(rows)
    assert result["count"]==2 and result["magnitude_bins"]["6+"]==1
    print("QuakeCatalog self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Summarize a local earthquake event CSV.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file: ap.error("CSV file is required")
    try:
        with a.file.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            required={"time","latitude","longitude","depth_km","magnitude"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames): raise ValueError("missing required CSV columns")
            result=summarize(reader)
    except (OSError,UnicodeError,ValueError,csv.Error) as exc: print(exc,file=sys.stderr); return 2
    print(json.dumps(result,indent=2) if a.json else f"{result['count']} events; mean magnitude {result.get('magnitude',{}).get('mean','n/a')}")
    for issue in result["issues"]: print(f"- {issue}",file=sys.stderr)
    return 0 if result["count"] else 1
if __name__=="__main__": raise SystemExit(main())
