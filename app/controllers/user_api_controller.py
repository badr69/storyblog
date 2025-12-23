from flask import jsonify, request
from app.services.user_service import UserService
from app.utils.security import sanitize_html, detect_sql_injection
from app.utils.validation_json import normalize_json


class UserApiController:

    @staticmethod
    def list_all_users():
        """
        Récupère tous les utilisateurs
        """
        users = UserService.list_all_users()
        return jsonify([
            {
                "id": u.id,
                "username": u.username,
                "email": u.email,
                "role_id": u.role_id
            } for u in users
        ]), 200

    @staticmethod
    def get_user_by_id(user_id):
        """
        Récupère un utilisateur par ID
        """
        user = UserService.get_user_by_id(user_id)
        if not user:
            return jsonify({"error": "User not found"}), 404
        return jsonify({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role_id": user.role_id
        }), 200

    @staticmethod
    def create_user():
        """
        Crée un utilisateur via JSON

        """
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "Invalid JSON format"}), 400

        username = sanitize_html(data.get("username", ""))
        email = sanitize_html(data.get("email", ""))
        password = sanitize_html(data.get("password", ""))
        role_id = int(data.get("role_id", 2))

        if detect_sql_injection(username) or detect_sql_injection(email):
            return jsonify({"error": "Invalid input detected"}), 400

        result, status = UserService.create_user(username, email, password, role_id)
        return jsonify(result), status

    @staticmethod
    def update_user(user_id):
        """
        Met à jour un utilisateur
        """
        data = normalize_json(request.get_json())
        if data is None:
            return jsonify({"error": "Invalid JSON format"}), 400

        username = sanitize_html(data.get("username", ""))
        email = sanitize_html(data.get("email", ""))
        role_id = int(data.get("role_id", 2))

        if detect_sql_injection(username) or detect_sql_injection(email):
            return jsonify({"error": "Invalid input detected"}), 400

        result, status = UserService.update_user(user_id, username, email, role_id)
        return jsonify(result), status

    @staticmethod
    def delete_user(user_id):
        """
        Supprime un utilisateur
        """
        result, status = UserService.delete_user(user_id)
        return jsonify(result), status
