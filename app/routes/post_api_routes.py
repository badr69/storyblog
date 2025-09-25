from flask import Blueprint
from app.controllers.post_api_controller import PostApiController

post_api_bp = Blueprint("post_api", __name__, url_prefix="/api/posts")

# Liste tous les posts
post_api_bp.add_url_rule("", "list_all_posts",PostApiController.list_all_posts, methods=["GET"])

# Récupère un post par ID
post_api_bp.add_url_rule("/<int:post_id>", "get_post_by_id",PostApiController.get_post_by_id, methods=["GET"])

# Crée un nouveau post
post_api_bp.add_url_rule("", "create_post",PostApiController.create_post, methods=["POST"])

# Met à jour un post existant
post_api_bp.add_url_rule("/<int:post_id>", "update_post",PostApiController.update_post, methods=["PUT"])

# Supprime un post
post_api_bp.add_url_rule("/<int:post_id>", "delete_post",PostApiController.delete_post, methods=["DELETE"])
