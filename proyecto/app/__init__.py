from flask import Flask
from flask_bootstrap import Bootstrap5

# creamos las instancias de Flask y de Bootstrap
app = Flask(__name__)
bootstrap = Bootstrap5(app)

# importamos las rutas
from app import routes