from flask import Flask, jsonify, request
app=Flask(__name__)
@app.post('/graphql')
def graphql():
    q=(request.get_json(silent=True) or {}).get('query','')
    if '__schema' in q: return jsonify(data={'__schema':{'types':[{'name':'User','fields':[{'name':'email'},{'name':'password'},{'name':'isAdmin'}]}]}})
    if 'updateUser' in q: return jsonify(data={'updateUser':{'role':'admin'}})
    return jsonify(data={'ok':True})
if __name__=='__main__': app.run('127.0.0.1',5029)
