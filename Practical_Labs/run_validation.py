"""Exercise each independent practical lab module with Flask's test client.

Container/VM based practicals are reported as blocked when their prerequisites
are not available; they are never replaced with claims about upstream targets.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json, subprocess, sys

ROOT=Path(__file__).parent
rows=[]

def module(n):
    file=ROOT/f'practical_{n:02d}'/'lab.py'
    spec=spec_from_file_location(f'practical_{n:02d}_lab',file)
    obj=module_from_spec(spec); spec.loader.exec_module(obj); return obj

def record(n,label,r):
    body=r.get_data(as_text=True)
    rows.append({'practical':n,'check':label,'status':r.status_code,'body':body[:300]})
    print(f'P{n:02} {label}: HTTP {r.status_code} {body.replace(chr(10)," ")[:145]}')

def blocked(n,reason):
    rows.append({'practical':n,'check':'prerequisite','status':'not run','body':reason})
    print(f'P{n:02} NOT RUN: {reason}')

m=module(5); c=m.app.test_client(); record(5,'role tampering',c.post('/login',data={'role':'admin'}))
blocked(6,'Requires Docker Juice Shop; Docker socket access is denied in this environment.')
blocked(7,'ModSecurity CRS and Juice Shop Docker run not performed; Docker socket access is denied.')
# The production probe is lab.py; toy_waf.py supplies only an offline unit fixture.
toy_spec=spec_from_file_location('practical_07_toy_waf',ROOT/'practical_07'/'toy_waf.py')
toy=module_from_spec(toy_spec); toy_spec.loader.exec_module(toy); c=toy.app.test_client()
record(7,'toy WAF literal signature',c.get('/search?q=OR%201%3D1'))
record(7,'toy WAF altered signature',c.get('/search?q=Or%2F%2A%2A%2F1%3D1'))
result=subprocess.run([sys.executable,str(ROOT/'practical_09'/'lab.py')],capture_output=True,text=True,check=True)
rows.append({'practical':9,'check':'manual static pattern scan','status':'completed','body':result.stdout.strip()})
print('P09 manual static pattern scan:',result.stdout.strip().replace('\n','; '))
m=module(10); c=m.app.test_client(); r=c.get('/fixed'); record(10,'fixed frame headers',r); print('P10 X-Frame-Options:',r.headers.get('X-Frame-Options'))
m=module(11); c=m.app.test_client(); record(11,'wrong password',c.post('/login',data={'username':'student','password':'bad'})); record(11,'training password',c.post('/login',data={'username':'student','password':'summer2026'}))
m=module(12); c=m.app.test_client(); record(12,'reflected payload',c.get('/reflected?q=%3Cscript%3Ealert(1)%3C/script%3E')); record(12,'escaped payload',c.get('/fixed?q=%3Cscript%3Ealert(1)%3C/script%3E'))
m=module(13); c=m.app.test_client(); record(13,'SQLi login bypass',c.post('/login',data={'username':"admin'--",'password':'bad'})); record(13,'blind predicate true',c.get('/profile?id=1%20AND%201=1')); record(13,'blind predicate false',c.get('/profile?id=1%20AND%201=2'))
m=module(15); c=m.app.test_client(); record(15,'CSRF-style POST',c.post('/change-email',data={'email':'changed@example.test'})); record(15,'missing CSRF token rejected',c.post('/fixed',data={'email':'x'})); record(15,'SSRF internal stub',c.get('/fetch?url=http://127.0.0.1:6000/admin/secrets'))
m=module(16); c=m.app.test_client(); record(16,'bounded command marker',c.get('/ping?host=127.0.0.1;%20id')); record(16,'metacharacters rejected',c.get('/fixed?host=x;%20id'))
blocked(17,'Requires the prepared PHP Docker image; Docker socket access is denied.')
blocked(18,'Requires the prepared PHP upload Docker image; Docker socket access is denied.')
m=module(19); c=m.app.test_client(); record(19,'Jinja arithmetic probe',c.get('/greet?name=%7B%7B7*7%7D%7D')); record(19,'safe template variable',c.get('/fixed?name=%7B%7B7*7%7D%7D'))
blocked(21,'Requires an isolated vulnerable VM; Nmap localhost scan failed with socket operation not permitted.')
blocked(22,'Requires upstream crAPI clone and Docker; GitHub DNS failed and Docker socket access is denied.')
m=module(23); c=m.app.test_client(); record(23,'debug route',c.get('/api/debug/health')); record(23,'restricted route',c.get('/api/admin/users'))
m=module(24); c=m.app.test_client(); record(24,'cross-owner object in fixture',c.get('/orders/1',headers={'Authorization':'Bearer student-token'})); record(24,'unauthenticated object denied',c.get('/orders/1'))
m=module(25); c=m.app.test_client(); record(25,'training password candidate',c.post('/login',data={'username':'student','password':'summer2026'}))
m=module(26); c=m.app.test_client(); record(26,'overexposed profile',c.get('/profile')); record(26,'mass assignment in fixture',c.put('/profile',json={'role':'admin'})); record(26,'protected-field fix',c.put('/profile-fixed',json={'role':'admin'}))
m=module(28); c=m.app.test_client(); record(28,'legacy API route',c.get('/api/v1/dashboard')); record(28,'debug/current route',c.get('/api/v2/dashboard'))
m=module(29); c=m.app.test_client(); record(29,'GraphQL introspection fixture',c.post('/graphql',json={'query':'{ __schema { types { name } } }'})); record(29,'unauthenticated mutation fixture',c.post('/graphql',json={'query':'mutation { updateUser { role } }'}))
m=module(30); c=m.app.test_client(); record(30,'anonymous object-list fixture',c.get('/bucket')); record(30,'anonymous object-read fixture',c.get('/bucket/training-report.csv')); record(30,'private-object fixture',c.get('/private/training-report.csv'))

dest=ROOT/'results'/'observed.json'; dest.parent.mkdir(exist_ok=True)
dest.write_text(json.dumps(rows,indent=2)+'\n')
print(f'Saved {len(rows)} checks to {dest}')
