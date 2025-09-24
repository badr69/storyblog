import os
from flask import Flask
from dotenv import load_dotenv
# from flask_login import login_manager
from flask_wtf import CSRFProtect
from app.models.user_model import UserModel


# from app.extensions.login_manager import login_manager


csrf = CSRFProtect()

def create_app():
    load_dotenv()  # Charge les variables depuis .env

    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change_me')

    csrf.init_app(app)  # Protection CSRF via Flask-WTF


    # login_manager.init_app(app)  # Init login manager **après** la création de l'app
    # login_manager.login_view = 'auth.login'  # nom de la route de login

    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp)

    from app.routes.user_api_routes import user_api_bp
    app.register_blueprint(user_api_bp)

    # Désactive CSRF pour l'API (JSON/fetch/Postman)
    csrf.exempt(user_api_bp)
    return app