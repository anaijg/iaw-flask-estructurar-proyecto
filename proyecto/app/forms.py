# importamos todo los necesario para formularios
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

# vamos a crear una clase por formulario
# el formulario de login tiene 4 campos (usuario, contraseña, recordar, enviar), por tanto 4 variables
class LoginForm(FlaskForm): 
    username = StringField('Usuario', validators=[DataRequired(), Length(min=2, max=20)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    remember_me = BooleanField('Recuérdame')
    submit = SubmitField('Iniciar sesión')
