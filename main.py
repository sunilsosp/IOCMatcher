import argparse, json, ipaddress
from pathlib import Path
def normalize(kind,value):
    value=str(value).strip()
    if kind=="ip": return str(ipaddress.ip_address(value))
    if kind=="domain": return value.rstrip(".").lower()
    if kind=="sha256":
        if len(value)!=64 or any(c not in "0123456789abcdefABCDEF" for c in value): raise ValueError("invalid SHA-256")
        return value.lower()
    raise ValueError("unsupported indicator type")
def match(indicators,events):
    index=set()
    for item in indicators:
        index.add((item["type"],normalize(item["type"],item["value"])))
    hits=[]
    for i,event in enumerate(events,1):
        for kind in ("ip","domain","sha256"):
            if kind not in event: continue
            try: value=normalize(kind,event[kind])
            except ValueError: continue
            if (kind,value) in index: hits.append({"event_line":i,"type":kind,"value":value})
    return hits
def main():
    p=argparse.ArgumentParser(); p.add_argument("indicators",type=Path); p.add_argument("events",type=Path); a=p.parse_args()
    indicators=json.loads(a.indicators.read_text(encoding="utf-8"))
    with a.events.open(encoding="utf-8") as f: events=[json.loads(line) for line in f if line.strip()]
    print(json.dumps(match(indicators,events),indent=2))
if __name__=="__main__": main()
