import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()




def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'cambio_seguro'),
        SQLALCHEMY_DATABASE_URI='sqlite:///../instance/seguridadvial.db',
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )


    db.init_app(app)


    with app.app_context():
        # importar rutas
        from . import routes, models
        db.create_all()


    return app