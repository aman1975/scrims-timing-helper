#!/usr/bin/env python3
"""Plan scrims IDP and match start timings."""
import sys
from datetime import datetime, timedelta

def parse(t):
    return datetime.strptime(t, "%H:%M")

def fmt(dt):
    return dt.strftime("%I:%M %p")

def schedule(idp_times, start_after=6, gap_min=30):
    rows=[]
    prev=None
    for t in idp_times:
        idp=parse(t)
        start=idp+timedelta(minutes=start_after)
        gap=None if prev is None else int((idp-prev).total_seconds()//60)
        ok=True if gap is None else gap>=gap_min
        rows.append((fmt(idp), fmt(start), gap, ok))
        prev=start
    return rows

if __name__=="__main__":
    times=sys.argv[1:] or ["13:04","14:24","19:20"]
    for idp,start,gap,ok in schedule(times):
        print(f"IDP {idp} | Start {start} | Gap {gap if gap is not None else '-'} min | {'OK' if ok else 'TOO CLOSE'}")
