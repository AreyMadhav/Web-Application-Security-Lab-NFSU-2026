"""Offline test fixture for a simple signature-based WAF normalization gap."""
from flask import Flask, request
app=Flask(__name__)
@app.get('/search')
def search():
    q=request.args.get('q','')
    if 'OR 1=1' in q: return 'Blocked by toy WAF rule',403
    return 'Allowed by toy WAF rule',200
