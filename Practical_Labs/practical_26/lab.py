from flask import Flask, jsonify, request
app=Flask(__name__); profile={'id':'u-100','name':'Training Student','role':'user','available_credit':100,'mfa_enabled':False}
@app.get('/profile')
def profile_get(): return jsonify(profile)
@app.put('/profile')
def vulnerable(): profile.update(request.get_json(silent=True) or {}); return jsonify(profile)
@app.put('/profile-fixed')
def fixed():
    d=request.get_json(silent=True) or {}
    if set(d)-{'name'}: return jsonify(error='Protected field'),400
    profile.update(d); return jsonify({k:profile[k] for k in ('id','name')})
if __name__=='__main__': app.run('127.0.0.1',5026)
