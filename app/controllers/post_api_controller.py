from flask import request, jsonify
from app.services.post_service import PostService
from app.utils.security import sanitize_html, detect_sql_injection
from app.utils.validation_json import normalize_json


class PostApiController:

    @staticmethod
    def list_all_posts():
        """
        Récupère tous les posts en JSON
        TODO: Ajouter pagination pour limiter la quantité de posts retournés
        """
        try:
            posts, status = PostService.list_all_posts()
            return jsonify(posts), status
        except Exception as e:
            print("[list_all_posts error]:", e)
            return jsonify({"error": "Impossible de récupérer les posts."}), 500

    @staticmethod
    def get_post_by_id(post_id):
        """
        Récupère un post par ID en JSON
        """
        try:
            post, status = PostService.get_post_by_id(post_id)
            return jsonify(post), status
        except Exception as e:
            print(f"[get_post_by_id error]: {e}")
            return jsonify({"error": "Erreur serveur"}), 500

    @staticmethod
    def create_post():
        """
        Création d’un post via JSON
        FixMe: user_id devrait être récupéré depuis le token JWT ou session, pas depuis JSON
        TODO: Ajouter vérification longueur titre/contenu
        """
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "JSON invalide"}), 400

        title = sanitize_html(data.get("title", ""))
        content = sanitize_html(data.get("content", ""))
        user_id = data.get("user_id")  # FixMe: sécuriser depuis session ou JWT

        if detect_sql_injection(title) or detect_sql_injection(content):
            return jsonify({"error": "Entrée invalide détectée"}), 400

        result, status = PostService.create_post(title, content, user_id)
        return jsonify(result), status

    @staticmethod
    def update_post(post_id):
        """
        Mise à jour d’un post via JSON
        FixMe: user_id doit venir de session/JWT pour éviter usurpation
        TODO: Ajouter contrôle si l'utilisateur est l'auteur
        """
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "JSON invalide"}), 400

        title = sanitize_html(data.get("title", ""))
        content = sanitize_html(data.get("content", ""))
        user_id = data.get("user_id")  # FixMe: sécuriser depuis session ou JWT

        if detect_sql_injection(title) or detect_sql_injection(content):
            return jsonify({"error": "Entrée invalide détectée"}), 400

        result, status = PostService.update_post(post_id, title, content, current_user_id=user_id)
        return jsonify(result), status

    @staticmethod
    def delete_post(post_id):
        """
        Supprime un post via JSON
        """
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
