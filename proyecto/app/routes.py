from flask import render_template
from app import app

#aquí ponemos las rutas 
@app.route('/')
def index():
    return render_template('index.html')