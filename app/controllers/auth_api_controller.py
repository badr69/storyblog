from flask import request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app.models.user_model import UserModel
from app.utils.security import verify_password


class AuthApiController:

    @staticmethod
    def login_api():
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        user = UserModel.authenticate(email, password)
        if not user:
            return jsonify({"error": "Email ou mot de passe incorrect"}), 401

        login_user(user)
        return jsonify({
            "message": "Connexion réussie",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        }), 200

    @staticmethod
    @login_required
    def logout_api():
        logout_user()
        return jsonify({"message": "Déconnexion réussie"}), 200

    @staticmethod
    @login_required
    def whoami():
        """Retourne l'utilisateur courant (utile pour debug Postman)"""
        return jsonify({
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "role": current_user.role
        }), 200
