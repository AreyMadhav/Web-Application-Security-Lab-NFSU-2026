from flask import Flask, make_response
app=Flask(__name__)
@app.get('/')
def vulnerable(): return '<h2>Training account</h2>'
@app.get('/fixed')
def fixed():
    r=make_response('<h2>Training account</h2>'); r.headers['X-Frame-Options']='DENY'; r.headers['Content-Security-Policy']="frame-ancestors 'none'"; return r
if __name__=='__main__': app.run('127.0.0.1',5010)
