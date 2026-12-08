from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<h1>hola mundo<h1>"

@app.route("/acerca")
def acerca():
    return '<a href="/acerca'