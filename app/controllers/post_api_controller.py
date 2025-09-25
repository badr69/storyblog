from flask import request, jsonify
from app.services.post_service import PostService
from app.utils.security import sanitize_html, detect_sql_injection
from app.utils.validation_json import normalize_json

class PostApiController:

    @staticmethod
    def list_all_posts():
        try:
            posts, status = PostService.list_all_posts()  # posts est une liste de dict
            return jsonify(posts), status
        except Exception as e:
            print("[list_all_posts error]:", e)
            return jsonify({"error": "Impossible de récupérer les posts."}), 500

    @staticmethod
    def get_post_by_id(post_id):
        post, status = PostService.get_post_by_id(post_id)
        return jsonify(post), status

    @staticmethod
    def create_post():
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "JSON invalide"}), 400

        title = sanitize_html(data.get("title", ""))
        content = sanitize_html(data.get("content", ""))
        user_id = data.get("user_id")

        if detect_sql_injection(title) or detect_sql_injection(content):
            return jsonify({"error": "Invalid input detected"}), 400

        result, status = PostService.create_post(title, content, user_id)
        return jsonify(result), status

    @staticmethod
    def update_post(post_id):
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "JSON invalide"}), 400

        title = sanitize_html(data.get("title", ""))
        content = sanitize_html(data.get("content", ""))
        user_id = data.get("user_id")

        if detect_sql_injection(title) or detect_sql_injection(content):
            return jsonify({"error": "Invalid input detected"}), 400

        result, status = PostService.update_post(post_id, title, content, current_user_id=user_id)
        return jsonify(result), status

    @staticmethod
    def delete_post(post_id):
        data = normalize_json(request.get_json()) or {}
        current_user_id = data.get("user_id")

        if not current_user_id:
            return jsonify({"error": "user_id requis pour supprimer le post."}), 400

        try:
            current_user_id = int(current_user_id)
        except ValueError:
            return jsonify({"error": "user_id invalide."}), 400

        result, status = PostService.delete_post(post_id, current_user_id)
        return jsonify(result), status
