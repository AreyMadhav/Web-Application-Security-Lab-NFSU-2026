from flask import Flask, jsonify
app=Flask(__name__)
@app.get('/bucket')
def list_objects(): return jsonify(objects=['sample.txt','training-report.csv'])
@app.get('/bucket/<name>')
def get_object(name): return 'synthetic training object' if name=='training-report.csv' else ('Not found',404)
@app.get('/private/<path:name>')
def denied(name): return jsonify(error='AccessDenied'),403
if __name__=='__main__': app.run('127.0.0.1',5030)
