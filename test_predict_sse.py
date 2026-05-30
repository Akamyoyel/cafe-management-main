import json
import urllib.request
import sys

data = {
    "date": "2026-05-29",
    "weather": ["비"],
    "events": ["지역 축제"],
    "customInput": "근처 대학교에서 축제가 열립니다.",
    "keywords": ["대학교","축제"]
}

req = urllib.request.Request('http://localhost:3000/api/predict', data=json.dumps(data).encode('utf-8'), headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=120) as resp:
    while True:
        line = resp.readline()
        if not line:
            break
        try:
            sys.stdout.buffer.write(line)
            sys.stdout.flush()
        except Exception:
            print(line)
