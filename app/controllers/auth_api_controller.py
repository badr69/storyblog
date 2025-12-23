from flask import request, jsonify
from app.services.auth_service import AuthService
from app.utils.security import sanitize_html, detect_sql_injection
from app.utils.validation_json import normalize_json

class AuthApiController:

    @staticmethod
    def register_api():
        """API REST pour inscription utilisateur"""
        data = normalize_json(request.get_json())
        if not data:
            return jsonify({"error": "JSON invalide"}), 400

        username = sanitize_html(data.get("username", ""))
        email = sanitize_html(data.get("email", ""))
        password = sanitize_html(data.get("password", ""))

        if detect_sql_injection(username) or detect_sql_injection(email):
            return jsonify({"error": "Entrée invalide détectée"}), 400
        result, status = AuthService.register_user(username, email, password)
        return jsonify(result), status

    @staticmethod
    def login_api():
        """API REST pour connexion utilisateur"""
        data = normalize_json(request.get_json())
        if not data:
            return jsonify({"error": "JSON invalide"}), 400

        email = sanitize_html(data.get("email", ""))
        password = sanitize_html(data.get("password", ""))

        if detect_sql_injection(email):
            return jsonify({"error": "Entrée invalide détectée"}), 400

        user, status = AuthService.login_user(email, password)
        if status == 200:
            return jsonify({
                "message": "Connexion réussie",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role_id": user.role_id
                }
            }), 200
        else:
            return jsonify(user), status

    @staticmethod
    def logout_api():
        """API REST pour déconnexion (optionnel, dépend de la gestion tokens)"""
        return jsonify({"message": "Déconnexion réussie"}), 200
