# Formularios en Flask con Flask-WTF

## 1. Introducción

Hasta ahora hemos creado aplicaciones Flask que muestran información mediante plantillas HTML. Sin embargo, muchas aplicaciones web necesitan recoger información de los usuarios.

Por ejemplo:

- Un formulario de inicio de sesión.
- Un formulario de registro de usuarios.
- Un formulario de contacto.
- Una encuesta de satisfacción.
- Un formulario para introducir los datos de un producto.

Para implementar formularios en Flask utilizaremos **Flask-WTF**, una extensión que integra la biblioteca WTForms con Flask.

Sus principales ventajas son:

- Permite definir los formularios mediante clases Python.
- Facilita la creación de distintos tipos de controles.
- Permite establecer validaciones para los datos introducidos.
- Incorpora protección frente a ataques CSRF.
- Facilita el procesamiento de los datos enviados por los usuarios.

## 2. Preparación del proyecto

Partiremos de la estructura de proyecto que hemos utilizado en los apuntes anteriores.

### 2.1. Instalación de Flask-WTF

Activamos el entorno virtual e instalamos la extensión:

```bash
pip install flask-wtf
```

Esta instalación también incorpora WTForms, que es la biblioteca encargada de definir los campos y las validaciones de los formularios.

### 2.2. Estructura del proyecto

Nuestro proyecto tendrá la siguiente estructura:

```text
proyecto/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── forms.py
│   ├── config.py
│   │
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── contacto.html
│       ├── registro.html
│       └── encuesta.html
│
└── run.py
```

Recordamos la función de cada fichero:

- `__init__.py`: crea la aplicación Flask, configura sus extensiones e importa las rutas.
- `routes.py`: define las rutas y procesa las solicitudes de los usuarios.
- `forms.py`: contiene las clases que representan los formularios.
- `config.py`: almacena la configuración de la aplicación.
- `run.py`: permite ejecutar la aplicación.
- `templates`: contiene las plantillas HTML.

## 3. Configuración de Flask-WTF

Antes de utilizar los formularios tenemos que configurar la aplicación.

### 3.1. Fichero config.py

Abrimos `config.py` y definimos la clase Config:

```python
class Config:
    SECRET_KEY = 'mi_clave_secreta'
```

La variable `SECRET_KEY` es necesaria para que Flask-WTF pueda proteger los formularios mediante tokens CSRF.

En una aplicación real debemos utilizar una clave secreta segura y evitar publicarla en el código.

### 3.2. Fichero __init__.py

Ahora tenemos que importar la clase Config y pasarla a nuestra aplicación Flask.

```python
from flask import Flask
from flask_bootstrap import Bootstrap5
from config import Config

# Creamos la aplicación Flask
app = Flask(__name__)

# Cargamos la configuración
app.config.from_object(Config)

# Inicializamos Bootstrap
bootstrap = Bootstrap5(app)

# Importamos las rutas
import routes
```

Con esto ya tenemos configurada la aplicación para trabajar con Flask-WTF.

## 4. Creación de formularios: forms.py

Los formularios se definen mediante clases Python que heredan de `FlaskForm`.

Cada atributo de la clase representa un campo del formulario.

Por ejemplo:

```python
class LoginForm(FlaskForm):
    username = StringField('Usuario')
    password = PasswordField('Contraseña')
    submit = SubmitField('Entrar')
```

En este ejemplo hemos definido tres campos:

- Un campo de texto para introducir el usuario.
- Un campo de contraseña.
- Un botón para enviar el formulario.

Para poder utilizar los diferentes tipos de campos necesitamos importarlos desde `wtforms`.

## 5. Tipos de controles disponibles

WTForms proporciona distintos tipos de campos que permiten construir formularios muy variados.

### 5.1. Campos de texto

| Clase | Función |
|---|---|
| `StringField` | Introducir texto. |
| `PasswordField` | Introducir contraseñas. |
| `TextAreaField` | Introducir textos largos. |
| `EmailField` | Introducir direcciones de correo electrónico. |
| `URLField` | Introducir direcciones web. |

Ejemplo:

```python
nombre = StringField('Nombre')
password = PasswordField('Contraseña')
email = EmailField('Correo electrónico')
web = URLField('Página web')
comentario = TextAreaField('Comentario')
```

### 5.2. Campos numéricos

| Clase | Función |
|---|---|
| `IntegerField` | Introducir números enteros. |
| `FloatField` | Introducir números decimales. |
| `DecimalField` | Introducir números decimales con precisión. |

Ejemplo:

```python
edad = IntegerField('Edad')
precio = FloatField('Precio')
```

### 5.3. Campos de selección

Permiten que el usuario seleccione una o varias opciones.

| Clase | Función |
|---|---|
| `BooleanField` | Casilla de verificación. |
| `RadioField` | Selección de una opción entre varias. |
| `SelectField` | Lista desplegable de selección única. |
| `SelectMultipleField` | Lista de selección múltiple. |

Ejemplo:

```python
aceptar = BooleanField('Acepto las condiciones')

genero = RadioField(
    'Género',
    choices=[
        ('hombre', 'Hombre'),
        ('mujer', 'Mujer'),
        ('otro', 'Otro')
    ]
)

ciclo = SelectField(
    'Ciclo formativo',
    choices=[
        ('smr', 'SMR'),
        ('asir', 'ASIR'),
        ('daw', 'DAW'),
        ('dam', 'DAM')
    ]
)

aficiones = SelectMultipleField(
    'Aficiones',
    choices=[
        ('deporte', 'Deporte'),
        ('lectura', 'Lectura'),
        ('informatica', 'Informática'),
        ('musica', 'Música')
    ]
)
```

En los campos que utilizan `choices` debemos indicar las opciones disponibles.

Cada opción está formada por dos valores: el primero es el valor interno que se almacenará y el segundo es el texto que verá el usuario.

### 5.4. Campos de fecha y hora

También podemos utilizar:

| Clase | Función |
|---|---|
| `DateField` | Introducir una fecha. |
| `DateTimeLocalField` | Introducir fecha y hora. |
| `TimeField` | Introducir una hora. |

Ejemplo:

```python
fecha = DateField('Fecha de nacimiento')
hora = TimeField('Hora')
```

### 5.5. Otros campos

| Clase | Función |
|---|---|
| `FileField` | Seleccionar un archivo. |
| `HiddenField` | Campo oculto. |
| `SubmitField` | Botón de envío. |

Ejemplo:

```python
archivo = FileField('Seleccionar archivo')
submit = SubmitField('Enviar')
```

**Importante:** definir un `FileField` no es suficiente para subir archivos. También hay que configurar el formulario HTML con `enctype="multipart/form-data"` y procesar el archivo en la ruta correspondiente.

---

## 6. Validación de formularios

Una de las ventajas de Flask-WTF es que permite establecer condiciones que deben cumplir los datos introducidos.

Para ello utilizamos los validadores de WTForms.

Los más habituales son:

| Validador | Función |
|---|---|
| `DataRequired()` | Obliga a introducir un valor. |
| `Length(min, max)` | Establece una longitud mínima y máxima. |
| `Email()` | Comprueba que el correo tenga un formato válido. |
| `EqualTo('campo')` | Comprueba que dos campos tengan el mismo valor. |
| `NumberRange(min, max)` | Establece un intervalo numérico. |
| `Regexp()` | Comprueba que el valor cumpla una expresión regular. |
| `Optional()` | Permite que un campo no se rellene. |

Para utilizarlos debemos importarlos:

```python
from wtforms.validators import (
    DataRequired,
    Length,
    Email,
    EqualTo,
    NumberRange
)
```

### Ejemplo de validación

```python
class RegistroForm(FlaskForm):

    username = StringField(
        'Usuario',
        validators=[
            DataRequired(),
            Length(min=3, max=20)
        ]
    )

    email = EmailField(
        'Correo electrónico',
        validators=[
            DataRequired(),
            Email()
        ]
    )

    edad = IntegerField(
        'Edad',
        validators=[
            DataRequired(),
            NumberRange(min=18, max=100)
        ]
    )
```

En este ejemplo:

- El nombre de usuario es obligatorio y debe tener entre 3 y 20 caracteres.
- El correo electrónico es obligatorio y debe tener un formato válido.
- La edad debe estar comprendida entre 18 y 100 años.

---

# 7. Ejemplo 1. Formulario de inicio de sesión

Vamos a crear nuestro primer formulario completo.

### 7.1. Definición del formulario

En `forms.py`:

```python
from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    PasswordField,
    BooleanField,
    SubmitField
)

from wtforms.validators import DataRequired, Length


class LoginForm(FlaskForm):

    username = StringField(
        'Usuario',
        validators=[
            DataRequired(),
            Length(min=2, max=20)
        ]
    )

    password = PasswordField(
        'Contraseña',
        validators=[
            DataRequired()
        ]
    )

    remember_me = BooleanField('Recuérdame')

    submit = SubmitField('Iniciar sesión')
```

### 7.2. Creación de la ruta

En `routes.py` importamos el formulario y los objetos necesarios:

```python
from flask import render_template, flash, redirect, url_for
from app import app
from forms import LoginForm
```

Creamos la ruta:

```python
@app.route('/login', methods=['GET', 'POST'])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        usuario = form.username.data

        flash(f'Bienvenido, {usuario}')

        return redirect(url_for('index'))

    return render_template('login.html', form=form)
```

¿Qué ocurre aquí?

1. Se crea una instancia del formulario.
2. Si el usuario accede mediante GET, se muestra el formulario vacío.
3. Si envía los datos mediante POST, se ejecutan las validaciones.
4. Si el formulario es válido, podemos acceder a los datos mediante `form.nombre_del_campo.data`.
5. Si no es válido, se vuelve a mostrar el formulario con los errores de validación.

**¿Qué hace `validate_on_submit()`?**

Comprueba que el formulario se ha enviado y que todos los campos cumplen las validaciones establecidas.

### 7.3. Creación de la plantilla

Creamos `login.html` dentro de `templates`:

```html
{% extends "base.html" %}

{% block content %}

<h2>Iniciar sesión</h2>

<form method="POST">

    {{ form.hidden_tag() }}

    <p>
        {{ form.username.label }}
        {{ form.username(size=32) }}
    </p>

    <p>
        {{ form.password.label }}
        {{ form.password(size=32) }}
    </p>

    <p>
        {{ form.remember_me() }}
        {{ form.remember_me.label }}
    </p>

    <p>
        {{ form.submit() }}
    </p>

</form>

{% endblock %}
```

Hay dos elementos importantes:

- `form.hidden_tag()`: genera los campos ocultos necesarios, incluido el token de protección CSRF.
- `form.campo()`: genera el control HTML correspondiente al campo definido en Python.

---

# 8. Ejemplo 2. Formulario de contacto

Ahora vamos a crear un formulario que permita a un usuario enviar una consulta.

En este ejemplo utilizaremos:

- Campos de texto.
- Campo de correo electrónico.
- Área de texto.
- Botón de envío.

### 8.1. Definición del formulario

Añadimos en `forms.py`:

```python
from wtforms import StringField, EmailField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length


class ContactoForm(FlaskForm):

    nombre = StringField(
        'Nombre',
        validators=[DataRequired()]
    )

    email = EmailField(
        'Correo electrónico',
        validators=[
            DataRequired(),
            Email()
        ]
    )

    asunto = StringField(
        'Asunto',
        validators=[
            DataRequired(),
            Length(max=100)
        ]
    )

    mensaje = TextAreaField(
        'Mensaje',
        validators=[
            DataRequired(),
            Length(min=10, max=500)
        ]
    )

    submit = SubmitField('Enviar mensaje')
```

### 8.2. Creación de la ruta

En `routes.py`:

```python
@app.route('/contacto', methods=['GET', 'POST'])
def contacto():

    form = ContactoForm()

    if form.validate_on_submit():

        nombre = form.nombre.data
        email = form.email.data
        mensaje = form.mensaje.data

        flash(f'Gracias por contactar con nosotros, {nombre}.')

        return redirect(url_for('index'))

    return render_template('contacto.html', form=form)
```

### 8.3. Creación de la plantilla

Creamos `contacto.html`:

```html
{% extends "base.html" %}

{% block content %}

<h2>Formulario de contacto</h2>

<form method="POST">

    {{ form.hidden_tag() }}

    <p>
        {{ form.nombre.label }}
        {{ form.nombre() }}
    </p>

    <p>
        {{ form.email.label }}
        {{ form.email() }}
    </p>

    <p>
        {{ form.asunto.label }}
        {{ form.asunto() }}
    </p>

    <p>
        {{ form.mensaje.label }}
        {{ form.mensaje(rows=5, cols=40) }}
    </p>

    {{ form.submit() }}

</form>

{% endblock %}
```

---

# 9. Ejemplo 3. Formulario de registro

En este ejemplo vamos a utilizar controles de selección, casillas de verificación y campos de contraseña.

El formulario permitirá registrar los datos básicos de un usuario.

### 9.1. Definición del formulario

En `forms.py`:

```python
from wtforms import (
    StringField,
    EmailField,
    PasswordField,
    IntegerField,
    SelectField,
    RadioField,
    BooleanField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo,
    NumberRange
)


class RegistroForm(FlaskForm):

    nombre = StringField(
        'Nombre',
        validators=[DataRequired()]
    )

    email = EmailField(
        'Correo electrónico',
        validators=[
            DataRequired(),
            Email()
        ]
    )

    edad = IntegerField(
        'Edad',
        validators=[
            DataRequired(),
            NumberRange(min=18, max=100)
        ]
    )

    ciclo = SelectField(
        'Ciclo formativo',
        choices=[
            ('smr', 'SMR'),
            ('asir', 'ASIR'),
            ('daw', 'DAW'),
            ('dam', 'DAM')
        ],
        validators=[DataRequired()]
    )

    modalidad = RadioField(
        'Modalidad',
        choices=[
            ('presencial', 'Presencial'),
            ('distancia', 'Distancia')
        ],
        validators=[DataRequired()]
    )

    password = PasswordField(
        'Contraseña',
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    confirm_password = PasswordField(
        'Repetir contraseña',
        validators=[
            DataRequired(),
            EqualTo('password', message='Las contraseñas no coinciden')
        ]
    )

    condiciones = BooleanField(
        'Acepto las condiciones',
        validators=[DataRequired()]
    )

    submit = SubmitField('Registrarse')
```

### 9.2. Creación de la ruta

En `routes.py`:

```python
@app.route('/registro', methods=['GET', 'POST'])
def registro():

    form = RegistroForm()

    if form.validate_on_submit():

        nombre = form.nombre.data
        email = form.email.data
        ciclo = form.ciclo.data

        flash(f'Usuario {nombre} registrado correctamente.')

        return redirect(url_for('index'))

    return render_template('registro.html', form=form)
```

### 9.3. Creación de la plantilla

Creamos `registro.html`:

```html
{% extends "base.html" %}

{% block content %}

<h2>Registro de usuario</h2>

<form method="POST">

    {{ form.hidden_tag() }}

    <p>
        {{ form.nombre.label }}
        {{ form.nombre() }}
    </p>

    <p>
        {{ form.email.label }}
        {{ form.email() }}
    </p>

    <p>
        {{ form.edad.label }}
        {{ form.edad() }}
    </p>

    <p>
        {{ form.ciclo.label }}
        {{ form.ciclo() }}
    </p>

    <p>
        {{ form.modalidad.label }}
        <br>
        {% for opcion in form.modalidad %}
            {{ opcion() }}
            {{ opcion.label }}
            <br>
        {% endfor %}
    </p>

    <p>
        {{ form.password.label }}
        {{ form.password() }}
    </p>

    <p>
        {{ form.confirm_password.label }}
        {{ form.confirm_password() }}
    </p>

    <p>
        {{ form.condiciones() }}
        {{ form.condiciones.label }}
    </p>

    {{ form.submit() }}

</form>

{% endblock %}
```

En este ejemplo podemos observar cómo se representa un campo `RadioField` mediante un bucle que recorre sus distintas opciones.

---

# 10. Ejemplo 4. Encuesta de satisfacción

Vamos a crear un último formulario que combine diferentes controles.

El usuario podrá indicar su valoración de un servicio, seleccionar varias opciones y añadir observaciones.

### 10.1. Definición del formulario

En `forms.py`:

```python
from wtforms import (
    StringField,
    SelectField,
    SelectMultipleField,
    IntegerField,
    BooleanField,
    TextAreaField,
    DateField,
    SubmitField
)

from wtforms.validators import DataRequired, NumberRange, Optional


class EncuestaForm(FlaskForm):

    nombre = StringField(
        'Nombre',
        validators=[DataRequired()]
    )

    fecha = DateField(
        'Fecha',
        validators=[DataRequired()]
    )

    valoracion = SelectField(
        'Valoración general',
        choices=[
            ('1', 'Muy mala'),
            ('2', 'Mala'),
            ('3', 'Normal'),
            ('4', 'Buena'),
            ('5', 'Excelente')
        ],
        validators=[DataRequired()]
    )

    puntuacion = IntegerField(
        'Puntuación (0-10)',
        validators=[
            DataRequired(),
            NumberRange(min=0, max=10)
        ]
    )

    aspectos = SelectMultipleField(
        '¿Qué aspectos destacaría?',
        choices=[
            ('atencion', 'Atención recibida'),
            ('calidad', 'Calidad del servicio'),
            ('precio', 'Precio'),
            ('rapidez', 'Rapidez')
        ],
        validators=[Optional()]
    )

    recomendaria = BooleanField(
        '¿Recomendaría este servicio?'
    )

    comentarios = TextAreaField(
        'Comentarios adicionales',
        validators=[Optional()]
    )

    submit = SubmitField('Enviar encuesta')
```

### 10.2. Creación de la ruta

En `routes.py`:

```python
@app.route('/encuesta', methods=['GET', 'POST'])
def encuesta():

    form = EncuestaForm()

    if form.validate_on_submit():

        nombre = form.nombre.data
        valoracion = form.valoracion.data
        puntuacion = form.puntuacion.data
        aspectos = form.aspectos.data
        recomendaria = form.recomendaria.data

        flash('Encuesta enviada correctamente.')

        return redirect(url_for('index'))

    return render_template('encuesta.html', form=form)
```

### 10.3. Creación de la plantilla

Creamos `encuesta.html`:

```html
{% extends "base.html" %}

{% block content %}

<h2>Encuesta de satisfacción</h2>

<form method="POST">

    {{ form.hidden_tag() }}

    <p>
        {{ form.nombre.label }}
        {{ form.nombre() }}
    </p>

    <p>
        {{ form.fecha.label }}
        {{ form.fecha() }}
    </p>

    <p>
        {{ form.valoracion.label }}
        {{ form.valoracion() }}
    </p>

    <p>
        {{ form.puntuacion.label }}
        {{ form.puntuacion() }}
    </p>

    <p>
        {{ form.aspectos.label }}
        <br>

        {% for opcion in form.aspectos %}
            {{ opcion() }}
            {{ opcion.label }}
            <br>
        {% endfor %}
    </p>

    <p>
        {{ form.recomendaria() }}
        {{ form.recomendaria.label }}
    </p>

    <p>
        {{ form.comentarios.label }}
        {{ form.comentarios(rows=5, cols=40) }}
    </p>

    {{ form.submit() }}

</form>

{% endblock %}
```

En este formulario hemos utilizado `SelectMultipleField`, que permite seleccionar varias opciones. En la plantilla recorremos las opciones para mostrarlas individualmente.

---

# 11. Mostrar los errores de validación

Hasta ahora hemos creado formularios que validan los datos, pero todavía no estamos mostrando los mensajes de error al usuario.

Podemos hacerlo directamente en las plantillas.

Por ejemplo, para el campo nombre:

```html
<p>
    {{ form.nombre.label }}
    {{ form.nombre() }}

    {% for error in form.nombre.errors %}
        <span style="color: red;">{{ error }}</span>
    {% endfor %}
</p>
```

Si el usuario deja el campo vacío, aparecerá el mensaje de error correspondiente a `DataRequired()`.

También podemos mostrar todos los errores de un formulario mediante un bucle:

```html
{% for campo in form %}
    {% for error in campo.errors %}
        <p style="color: red;">{{ error }}</p>
    {% endfor %}
{% endfor %}
```

De esta forma podemos informar al usuario de los errores que debe corregir antes de enviar el formulario.

---

# 12. Mostrar mensajes flash

En las rutas hemos utilizado la función `flash()` para mostrar mensajes cuando una operación se realiza correctamente.

Para que estos mensajes aparezcan en pantalla, tenemos que incorporarlos en `base.html`.

Podemos añadir el siguiente código:

```html
{% with messages = get_flashed_messages() %}

    {% if messages %}

        <ul>
            {% for message in messages %}
                <li>{{ message }}</li>
            {% endfor %}
        </ul>

    {% endif %}

{% endwith %}
```

Así, cuando una ruta ejecute:

```python
flash('Formulario enviado correctamente.')
```

el mensaje aparecerá en las páginas que hereden de `base.html`.

---

# 13. Incorporar enlaces a los formularios

Para acceder a los distintos formularios podemos modificar el menú de navegación de `base.html`.

Utilizaremos `url_for()` para generar las direcciones de las rutas:

```html
<nav>
    <ul class="nav nav-pills">

        <li class="nav-item">
            <a class="nav-link" href="{{ url_for('index') }}">
                Inicio
            </a>
        </li>

        <li class="nav-item">
            <a class="nav-link" href="{{ url_for('login') }}">
                Login
            </a>
        </li>

        <li class="nav-item">
            <a class="nav-link" href="{{ url_for('contacto') }}">
                Contacto
            </a>
        </li>

        <li class="nav-item">
            <a class="nav-link" href="{{ url_for('registro') }}">
                Registro
            </a>
        </li>

        <li class="nav-item">
            <a class="nav-link" href="{{ url_for('encuesta') }}">
                Encuesta
            </a>
        </li>

    </ul>
</nav>
```

---

# 14. Resumen: funcionamiento de Flask-WTF

El proceso de creación y procesamiento de un formulario sigue estos pasos:

1. Instalamos Flask-WTF.
2. Configuramos la aplicación mediante `SECRET_KEY`.
3. Creamos una clase que hereda de `FlaskForm`.
4. Definimos los campos que tendrá el formulario.
5. Añadimos las validaciones necesarias.
6. Creamos una ruta que admita los métodos GET y POST.
7. Instanciamos el formulario dentro de la ruta.
8. Comprobamos si el formulario se ha enviado y es válido mediante `validate_on_submit()`.
9. Accedemos a los datos mediante `form.nombre_del_campo.data`.
10. Creamos una plantilla HTML que muestra los campos del formulario.

**Esquema general:**

```text
           forms.py
               |
      Definición del formulario
               |
               v
           routes.py
               |
       Crear una instancia
               |
               v
          plantilla HTML
               |
       El usuario introduce
           los datos
               |
               v
          Método POST
               |
               v
     validate_on_submit()
               |
          +----+----+
          |         |
        Válido   No válido
          |         |
          v         v
      Procesar   Mostrar de nuevo
       los datos  el formulario
          |
          v
       Redirigir
```

**Una última consideración:** Flask-WTF se encarga de recoger y validar los datos, pero no los guarda automáticamente en una base de datos. Para almacenar la información tendremos que implementar posteriormente la lógica correspondiente, por ejemplo, utilizando SQLAlchemy.