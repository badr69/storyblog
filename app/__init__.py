import os
from flask import Flask
from dotenv import load_dotenv
from flask_wtf import CSRFProtect
# from app.models.user_model import UserModel
# from app.extensions.login_manager import login_manager


csrf = CSRFProtect()

def create_app():
    load_dotenv()  # Charge les variables depuis .env

    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change_me')

    csrf.init_app(app)  # Protection CSRF via Flask-WTF

    login_manager.init_app(app)  # Init login manager **après** la création de l'app
    login_manager.login_view = 'auth.login'  # nom de la route de login

    return app