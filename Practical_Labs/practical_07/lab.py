"""Compare two training requests against the local ModSecurity proxy."""
import requests
BASE='http://127.0.0.1:8087/rest/products/search'
for q in ["training", "' OR 1=1--", "' Or/**/1=1--"]:
    try:
        r=requests.get(BASE,params={'q':q},timeout=10)
        print(f'{q!r}: HTTP {r.status_code}')
    except requests.RequestException as exc:
        print(f'{q!r}: target unavailable ({exc})')
