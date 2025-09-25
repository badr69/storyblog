from flask import Blueprint, render_template, abort
from app.controllers.post_controller import PostController
from flask_login import login_required

post_bp = Blueprint('post', __name__, url_prefix="/posts")

# Liste tous les posts
@post_bp.route("/")
def list_all_posts():
    return PostController.list_all_posts()

# Affiche un post par ID
@post_bp.route("/<int:post_id>")
def get_post_by_id(post_id):
    post = PostController.get_post_by_id(post_id)
    if not post:
        abort(404)  # renvoie une erreur 404 si le post n'existe pas
    return render_template("post/view_post.html", post=post)

# Créer un post (GET pour formulaire, POST pour soumission)
@post_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_post():
    return PostController.create_post()

# Mettre à jour un post (GET pour formulaire, POST pour soumission)
@post_bp.route("/update/<int:post_id>", methods=["GET", "POST"])
@login_required
def update_post(post_id):
    return PostController.update_post(post_id)

# Supprimer un post
@post_bp.route("/delete/<int:post_id>", methods=["POST"])
@login_required
def delete_post(post_id):
    return PostController.delete_post(post_id)
