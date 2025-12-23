from flask import Blueprint
from app.controllers.user_api_controller import UserApiController

user_api_bp = Blueprint("user_api", __name__, url_prefix="/api/users")

# Liste tous les utilisateurs
user_api_bp.add_url_rule(
    "",
    view_func=UserApiController.list_all_users,
    methods=["GET"]
)

# Récupère un utilisateur par ID
user_api_bp.add_url_rule(
    "/<int:user_id>",
    view_func=UserApiController.get_user_by_id,
    methods=["GET"]
)

# Crée un utilisateur
user_api_bp.add_url_rule(
    "",
    view_func=UserApiController.create_user,
    methods=["POST"]
)

# Met à jour un utilisateur
user_api_bp.add_url_rule(
    "/<int:user_id>",
    view_func=UserApiController.update_user,
    methods=["PUT"]
)

# Supprime un utilisateur
user_api_bp.add_url_rule(
    "/<int:user_id>",
    view_func=UserApiController.delete_user,
    methods=["DELETE"]
)
