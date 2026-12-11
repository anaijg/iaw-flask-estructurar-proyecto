from flask import render_template
from app import app

#aquí ponemos las rutas 
@app.route('/')
def index():
    return render_template('index.html')

#cargamos la página de login
@app.route('/login')
def login():
    return render_template('login.html')

#cargamos la página de contacto
@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

#cargamos la página de contacto
@app.route('/registro')
def registro():
    return render_template('registro.html')

# añadimos una ruta para gestionar el error 404
@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html')