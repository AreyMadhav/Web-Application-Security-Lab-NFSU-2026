from flask import Flask, request
app=Flask(__name__); email={'value':'student@example.test'}; csrf='local-token'
@app.post('/change-email')
def vulnerable(): email['value']=request.form.get('email',''); return email['value']
@app.post('/fixed')
def fixed():
    if request.form.get('csrf_token')!=csrf: return 'CSRF token invalid',403
    email['value']=request.form.get('email',''); return email['value']
@app.get('/fetch')
def ssrf_training_fixture():
    if request.args.get('url')=='http://127.0.0.1:6000/admin/secrets': return 'INTERNAL TRAINING DATA: local-demo-only'
    return 'Fixture URL unavailable',404
if __name__=='__main__': app.run('127.0.0.1',5015)
