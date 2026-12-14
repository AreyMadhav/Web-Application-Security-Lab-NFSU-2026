from flask import Flask, jsonify
app=Flask(__name__)
@app.get('/api/debug/health')
def health(): return jsonify(status='ok',version='training-fixture-1')
@app.get('/api/admin/users')
def admin(): return jsonify(error='Forbidden'),403
if __name__=='__main__': app.run('127.0.0.1',5023)
