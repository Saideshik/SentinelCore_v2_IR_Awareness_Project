#!/usr/bin/env python3
"""Simple IOC enrichment with VirusTotal v3 API.
Usage:
  python vt_enrich.py iocs_sample.csv > vt_results.json
Environment:
  export VT_API_KEY=your_api_key_here
"""
import os, sys, csv, json, requests

API_KEY = os.getenv("VT_API_KEY")
if not API_KEY:
    print("ERROR: Set VT_API_KEY env var", file=sys.stderr)
    sys.exit(1)

BASE = "https://www.virustotal.com/api/v3/"

def vt_get(path):
    r = requests.get(BASE + path, headers={"x-apikey": API_KEY})
    r.raise_for_status()
    return r.json()

def enrich_ioc(ioc):
    if "." in ioc and not ":" in ioc:
        # assume domain or IP
        endpoint = ("ip_addresses/" if ioc.replace('.', '').isdigit() else "domains/") + ioc
    else:
        endpoint = "files/" + ioc  # hash
    try:
        data = vt_get(endpoint)
        rep = data.get("data", {}).get("attributes", {}).get("reputation", None)
        return {"ioc": ioc, "endpoint": endpoint, "reputation": rep, "raw": data}
    except Exception as e:
        return {"ioc": ioc, "error": str(e)}

def main():
    if len(sys.argv) < 2:
        print("Usage: vt_enrich.py <ioc_csv>", file=sys.stderr); sys.exit(2)
    out = []
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row: continue
            ioc = row[0].strip()
            if not ioc or ioc.lower().startswith("ioc"): continue
            out.append(enrich_ioc(ioc))
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
