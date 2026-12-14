from flask import Flask, request, render_template_string
from jinja2 import Template
app=Flask(__name__)
@app.get('/greet')
def vulnerable(): return Template('<h1>Hello '+request.args.get('name','Guest')+'!</h1>').render()
@app.get('/fixed')
def fixed(): return render_template_string('<h1>Hello {{ name }}!</h1>',name=request.args.get('name','Guest'))
if __name__=='__main__': app.run('127.0.0.1',5019)
