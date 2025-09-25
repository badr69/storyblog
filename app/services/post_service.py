import psycopg2
from flask import request, jsonify

from app.models.post_model import PostModel
from app.models.user_model import UserModel
from werkzeug.security import generate_password_hash


class PostService:
    @staticmethod
    def create_post(title: str, content: str, user_id: int):
        if not title or not content:
            return {"error": "Le titre et le contenu sont requis."}, 400

        post_id = PostModel.create_post(title, content, user_id)
        if post_id:
            return {"message": "Post créé avec succès.", "post_id": post_id}, 201
        return {"error": "Impossible de créer le post."}, 500

    @staticmethod
    def get_post_by_id(post_id: int):
        post = PostModel.get_post_by_id(post_id)
        if post:
            return post, 200
        return {"error": "Post non trouvé."}, 404

    @staticmethod
    def list_all_posts():
        posts = PostModel.list_all_posts()  # récupère une liste de PostModel
        posts_data = []
        for p in posts:
            posts_data.append({
                "id": p.id,
                "title": p.title,
                "content": p.content,
                "user_id": p.user_id,
                "username": getattr(p, "username", None),
                "created_at": p.created_at.isoformat() if p.created_at else None,
                "updated_at": getattr(p, "updated_at", None)
            })
        return posts_data, 200

    @staticmethod
    def list_posts_by_user(user_id: int):
        posts = PostModel.list_posts_by_user(user_id)
        posts_data = []
        for p in posts:
            posts_data.append({
                "id": p.id,
                "title": p.title,
                "content": p.content,
                "user_id": p.user_id,
                "username": getattr(p, "username", None),
                "created_at": p.created_at.isoformat() if p.created_at else None,
                "updated_at": getattr(p, "updated_at", None)
            })
        return posts_data, 200

    @staticmethod
    def update_post(post_id: int, title: str, content: str, current_user_id: int):
        post = PostModel.get_post_by_id(post_id)
        if not post:
            return {"error": "Post non trouvé."}, 404

        if post.user_id != current_user_id:
            return {"error": "Vous n'êtes pas autorisé à modifier ce post."}, 403

        success = PostModel.update_post(post_id, title, content)
        if success:
            return {"message": "Post mis à jour avec succès."}, 200
        return {"error": "Impossible de mettre à jour le post."}, 500

    @staticmethod
    def delete_post(post_id: int, current_user_id: int):
        post = PostModel.get_post_by_id(post_id)
        if not post:
            return {"error": "Post non trouvé."}, 404

        if post.user_id != current_user_id:
            return {"error": "Vous n'êtes pas autorisé à supprimer ce post."}, 403

        success = PostModel.delete_post(post_id)
        if success:
            return {"message": "Post supprimé avec succès."}, 200
        return {"error": "Impossible de supprimer le post."}, 500

    # @staticmethod
    # def delete_post(post_id: int, current_user_id: int):
    #     post = PostModel.get_post_by_id(post_id)
    #     if not post:
    #         return {"error": "Post non trouvé."}, 404
    #
    #     if post.user_id != current_user_id:
    #         return {"error": "Vous n'êtes pas autorisé à supprimer ce post."}, 403
    #
    #     success = PostModel.delete_post(post_id)
    #     if success:
    #         return {"message": "Post supprimé avec succès."}, 200
    #     return {"error": "Impossible de supprimer le post."}, 500
