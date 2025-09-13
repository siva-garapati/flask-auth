from flask import Flask, jsonify
from datetime import timedelta
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = 'a_very_secure_and_secret_key'

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///results.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=5)
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    db.init_app(app)

    from .routes import main
    app.register_blueprint(main)

    # with app.app_context():
    #     db.drop_all()
    #     db.create_all()

    return app