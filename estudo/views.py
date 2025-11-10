#-----------------IMPORTAÇÃO DAS BIBLIOTECAS----------
from estudo import app
from flask import render_template

#----------------------ROTA--------------------------
@app.route('/')
def homepage():
    return render_template("index.html")