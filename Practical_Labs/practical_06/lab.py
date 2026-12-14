"""Probe the Juice Shop container after docker compose up -d."""
import requests
BASE='http://127.0.0.1:3006'
if __name__=='__main__':
    r=requests.get(BASE,timeout=10)
    print(f'HTTP {r.status_code}; server={r.headers.get("Server","not disclosed")}')
    print(r.text[:160])
