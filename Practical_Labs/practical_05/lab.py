from flask import Flask, request
app=Flask(__name__)
@app.post('/login')
def login():
    return 'Welcome, administrator!' if request.form.get('role')=='admin' else 'Welcome, user!'
if __name__=='__main__': app.run('127.0.0.1',5005)
