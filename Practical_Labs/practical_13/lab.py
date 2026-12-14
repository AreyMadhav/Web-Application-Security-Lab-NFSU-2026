from flask import Flask, request
import sqlite3
app=Flask(__name__); db=sqlite3.connect(':memory:',check_same_thread=False)
db.executescript("CREATE TABLE users(id,username,password); INSERT INTO users VALUES(1,'admin','training-pass');")
@app.post('/login')
def login():
    q=f"SELECT * FROM users WHERE username='{request.form.get('username','')}' AND password='{request.form.get('password','')}'"
    try: row=db.execute(q).fetchone()
    except sqlite3.Error as e: return str(e),400
    return ('Login accepted',200) if row else ('Login denied',401)
@app.get('/profile')
def profile():
    try: row=db.execute('SELECT * FROM users WHERE id='+request.args.get('id','0')).fetchone()
    except sqlite3.Error as e: return str(e),400
    return (f'User found: {row[1]}',200) if row else ('User not found',404)
if __name__=='__main__': app.run('127.0.0.1',5013)
