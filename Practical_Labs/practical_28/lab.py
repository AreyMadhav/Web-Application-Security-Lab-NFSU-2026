from flask import Flask, jsonify
app=Flask(__name__)
@app.get('/api/v1/dashboard')
def old(): return jsonify(version='v1',debug='legacy training fixture')
@app.get('/api/v2/dashboard')
def new(): return jsonify(version='v2',status='current')
if __name__=='__main__': app.run('127.0.0.1',5028)
