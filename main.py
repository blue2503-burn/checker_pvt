import json
from datetime import datetime
import requests
from config import API_URL,HEADERS,PAYLOAD
from notifier import send

r = requests.post(API_URL, headers=HEADERS, json=PAYLOAD, timeout=30)

print("=" * 60)
print("Status Code:", r.status_code)
print("Content-Type:", r.headers.get("content-type"))
print("=" * 60)
print(r.text[:1500])
print("=" * 60)

r.raise_for_status()

data = r.json()

dates={d["dt"] for d in data["output"]["days"]}

found=False
for s in data["output"]["showTimeSessions"]:
    if "THE ODYSSEY" in s["movie"]["filmName"].upper():
        found=True
        break

if not found:
    send("🔵 Odyssey","Movie not found today.",3447003)
    raise SystemExit

try:
    old=json.load(open("dates.json"))["dates"]
except:
    old=[]

old=set(old)
new=sorted(dates-old)

if new:
    msg="🚨 New dates detected\n\nAdded:\n"+"\n".join(new)+"\n\nCurrent:\n"+"\n".join(sorted(dates))
    send("🚨 Odyssey Update",msg,16711680)
else:
    try:
        st=json.load(open("state.json"))
    except:
        st={"last_hourly_message":""}
    now=datetime.utcnow()
    send_now=False
    if not st["last_hourly_message"]:
        send_now=True
    else:
        last=datetime.fromisoformat(st["last_hourly_message"])
        if (now-last).total_seconds()>=3600:
            send_now=True
    if send_now:
        send("🟢 Odyssey Monitor","No new dates.\n\nCurrent:\n"+"\n".join(sorted(dates)),65280)
        json.dump({"last_hourly_message":now.isoformat()},open("state.json","w"),indent=2)

json.dump({"dates":sorted(dates)},open("dates.json","w"),indent=2)
