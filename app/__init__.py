import os
from flask import Flask
from dotenv import load_dotenv
from flask_wtf import CSRFProtect
from flask_login import LoginManager
from app.models.user_model import UserModel

csrf = CSRFProtect()
login_manager = LoginManager()  # ✅ on instancie LoginManager

def create_app():
    load_dotenv()

    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change_me')

    # Init extensions
    csrf.init_app(app)
    login_manager.init_app(app)   # ✅ branche login_manager sur app
    login_manager.login_view = "auth.login"  # route de login (à adapter selon ton blueprint)

    # Définir comment charger un utilisateur par ID
    @login_manager.user_loader
    def load_user(user_id):
        return UserModel.get_user_by_id(user_id)

#TODO: Enregistrement Des Blueprints
    # Blueprints main
    from app.routes.main_routes import main_bp
    app.register_blueprint(main_bp)

    from app.routes.dash_routes import dash_bp
    app.register_blueprint(dash_bp)

    # Blueprints users
    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp)

    from app.routes.user_api_routes import user_api_bp
    app.register_blueprint(user_api_bp)

    # Blueprints posts
    from app.routes.post_routes import post_bp
    app.register_blueprint(post_bp)

    from app.routes.post_api_routes import post_api_bp
    app.register_blueprint(post_api_bp)

    from app.routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)

    from app.routes.auth_api_routes import auth_api_bp
    app.register_blueprint(auth_api_bp)

    # Désactive CSRF pour API
    csrf.exempt(user_api_bp)
    csrf.exempt(post_api_bp)
    csrf.exempt(auth_api_bp)

    return app



# import os
# from flask import Flask
# from dotenv import load_dotenv
# from flask_login import login_manager
# from flask_wtf import CSRFProtect
# from app.models.user_model import UserModel
#
#
# from app.extensions.login_manager import login_manager
#
#
# csrf = CSRFProtect()
#
# def create_app():
#     load_dotenv()  # Charge les variables depuis .env
#
#     app = Flask(__name__, template_folder="templates", static_folder="static")
#     app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'change_me')
#
#     csrf.init_app(app)  # Protection CSRF via Flask-WTF
#
#
#     login_manager.init_app(app)  # Init login manager **après** la création de l'app
#     login_manager.login_view = 'auth.login'  # nom de la route de login
#
#     from app.routes.user_routes import user_bp
#     app.register_blueprint(user_bp)
#
#     from app.routes.user_api_routes import user_api_bp
#     app.register_blueprint(user_api_bp)
#
#     from app.routes.post_routes import post_bp
#     app.register_blueprint(post_bp)
#
#     from app.routes.post_api_routes import post_api_bp
#     app.register_blueprint(post_api_bp)
#
#
#     # Désactive CSRF pour l'API (JSON/fetch/Postman)
#     csrf.exempt(user_api_bp)
#     csrf.exempt(post_api_bp)
#     return app