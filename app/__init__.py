from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager


db = SQLAlchemy()
jwt = JWTManager()


def create_app():
    app = Flask(__name__)

    # -------------------
    # Configuration
    # -------------------
    app.config["SECRET_KEY"] = "dev-secret-key"   # change in production
    app.config["JWT_SECRET_KEY"] = "jwt-secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///campus.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

  
    db.init_app(app)
    jwt.init_app(app)

    # -------------------
    # Register blueprints
    # -------------------
    from app.routes import api
    app.register_blueprint(api, url_prefix="/api")

    return app
