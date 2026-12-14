from flask import Flask, request
from markupsafe import escape
app=Flask(__name__)
@app.get('/reflected')
def reflected(): return 'Search: '+request.args.get('q','')
@app.get('/fixed')
def fixed(): return 'Search: '+str(escape(request.args.get('q','')))
if __name__=='__main__': app.run('127.0.0.1',5012)
