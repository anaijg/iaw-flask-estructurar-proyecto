from flask import render_template
from app import app

#aquí ponemos las rutas 
@app.route('/')
def index():
    return render_template('index.html')

# añadimos una ruta para gestionar el error 404
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html')