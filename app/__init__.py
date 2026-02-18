from flask import Flask 
from .config import Config 
from .extentions import jwt 
from api.v1.auth_routes import auth_bp 
from api.v1.license_routes import license_bp 
from errors.handlers import register_error_handlers 

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    jwt.init_app(app)

    register_error_handlers(app)

    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    app.register_blueprint(license_bp, url_prefix="/api/v1/license")

    return app 

