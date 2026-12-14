from flask import render_template, flash, redirect, url_for
from app import app
from app.forms import LoginForm

#aquí ponemos las rutas 
@app.route('/')
def index():
    return render_template('index.html')

#cargamos la página de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    # llamamos a la clase que hemos creado para este formulario en forms.py
    form = LoginForm()
    # si es válido lo que introducimos en el formulario
    if form.validate_on_submit():
        flash('Inicio de sesión exitoso para el usuario {}.'.format(form.username.data), 'success')  
        # return redirect(url_for('index'))
    return render_template('login.html', form=form)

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