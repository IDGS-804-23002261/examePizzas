from flask import Flask, render_template
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
from flask_migrate import Migrate
from models import db

from pedidos import pedidos
from consultas import consultas

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

app.register_blueprint(pedidos, url_prefix='/pedidos')
app.register_blueprint(consultas, url_prefix='/consultas')

db.init_app(app)
migrate = Migrate(app, db)
csrf = CSRFProtect(app)

@app.route('/')
@app.route('/index')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)