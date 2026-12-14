from flask import Flask, request
app=Flask(__name__); users={'student':'summer2026'}
@app.post('/login')
def login(): return ('Login successful',200) if users.get(request.form.get('username'))==request.form.get('password') else ('Invalid credentials',401)
if __name__=='__main__': app.run('127.0.0.1',5025)
