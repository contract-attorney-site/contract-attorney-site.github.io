#!/usr/bin/env python3
"""Refreshes data.json: GoatCounter public total (no API key). Edit payhip/tasks by hand or via make_data.py."""
import json,urllib.request,datetime
d=json.load(open("data.json"))
try:
    r=json.load(urllib.request.urlopen("https://%s.goatcounter.com/counter/TOTAL.json"%d["traffic"]["goatcounter"]["site"],timeout=15))
    t=int(r["count"].replace(" ","").replace(",",""))
    d["traffic"]["goatcounter"]["total"]=max(t,d["traffic"]["goatcounter"]["total"])
except Exception as e: print("goatcounter skipped",e)
d["updated"]=datetime.date.today().isoformat()
json.dump(d,open("data.json","w"),ensure_ascii=False,indent=1)
