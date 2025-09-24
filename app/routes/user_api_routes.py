from flask import Blueprint
from app.controllers.user_api_controller import UserApiController

user_api_bp = Blueprint("user_api", __name__, url_prefix="/api/users")

user_api_bp.add_url_rule("", "list_all_users", UserApiController.list_all_users, methods=["GET"])
user_api_bp.add_url_rule("/<int:user_id>", "get_user_by_id", UserApiController.get_user_by_id, methods=["GET"])
user_api_bp.add_url_rule("", "create_user", UserApiController.create_user, methods=["POST"])
user_api_bp.add_url_rule("/<int:user_id>", "update_user", UserApiController.update_user, methods=["PUT"])
user_api_bp.add_url_rule("/<int:user_id>", "delete_user", UserApiController.delete_user, methods=["DELETE"])
