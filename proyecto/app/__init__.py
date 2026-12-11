from flask import Flask
from flask_bootstrap import Bootstrap5
# tenemos que importar también las configuraciones
from app.config import Config

# creamos las instancias de Flask y de Bootstrap
app = Flask(__name__)
bootstrap = Bootstrap5(app)
# si hemos puesto algo en Config, para que se cargue tenemos que poner:
app.config.from_object(Config)


# importamos las rutas
from app import routes