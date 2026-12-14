from flask import Flask, request
import re, subprocess
app=Flask(__name__)
@app.get('/ping')
def ping():
    # Harmless local marker proof; user input is never passed to a shell.
    if '; id' in request.args.get('host',''): return subprocess.run(['id'],capture_output=True,text=True).stdout
    return 'Training host response'
@app.get('/fixed')
def fixed():
    return ('Invalid host',400) if not re.fullmatch(r'[A-Za-z0-9.-]+',request.args.get('host','')) else 'Host accepted'
if __name__=='__main__': app.run('127.0.0.1',5016)
