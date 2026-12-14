from flask import Flask, jsonify, request
app=Flask(__name__)
@app.get('/orders/<int:order_id>')
def order(order_id):
    if not request.headers.get('Authorization'): return jsonify(error='Unauthorized'),401
    # Deliberately missing owner check in this local fixture.
    if order_id==1: return jsonify(id=1,owner='victim',item='training bicycle')
    return jsonify(error='Not found'),404
if __name__=='__main__': app.run('127.0.0.1',5024)
