import psycopg2
from werkzeug.security import generate_password_hash
from app.models.user_model import UserModel
from app.services.role_service import RoleService
from app.utils.security import sanitize_html, detect_sql_injection


class UserService:

    @staticmethod
    def list_all_users():
        """Récupère tous les utilisateurs depuis le modèle"""
        try:
            return UserModel.list_all_users()
        except Exception as exc:
            print("[Service] list_all_users:", exc)
            return []

    @staticmethod
    def get_by_username(username):
        """Récupère un utilisateur par username"""
        try:
            return UserModel.get_by_username(username)
        except Exception as exc:
            print("[Service] get_by_username:", exc)
            return None

    @staticmethod
    def get_user_by_id(user_id: int):
        """Récupère un utilisateur par ID"""
        try:
            return UserModel.get_user_by_id(user_id)
        except Exception as exc:
            print("[Service] get_user_by_id:", exc)
            return None

    @staticmethod
    def create_user(username: str, email: str, password: str, role_id: int):
        """
        Crée un utilisateur
        """
        try:
            # Nettoyage et vérification des inputs
            username = sanitize_html(username)
            email = sanitize_html(email)
            password = sanitize_html(password)

            if detect_sql_injection(username) or detect_sql_injection(email):
                return {"error": "Entrée invalide détectée."}, 400

            # Vérifier si l'email existe déjà
            if UserModel.get_by_email(email):
                return {"error": "Email déjà utilisé."}, 400

            # Hash du mot de passe
            hashed_password = generate_password_hash(password, method="scrypt")

            # Création de l'utilisateur via le modèle
            success = UserModel.create_user(username, email, hashed_password, role_id)
            if not success:
                return {"error": "Création utilisateur échouée."}, 500

            return {"message": "Utilisateur créé avec succès."}, 201

        except Exception as exc:
            print("[Service] create_user:", exc)
            return {"error": "Erreur serveur."}, 500

    @staticmethod
    def update_user(user_id, username, email, role_id):
        """
        Met à jour un utilisateur
        """
        try:
            username = sanitize_html(username)
            email = sanitize_html(email)

            if detect_sql_injection(username) or detect_sql_injection(email):
                return {"error": "Entrée invalide détectée."}, 400

            user = UserModel.get_user_by_id(user_id)
            if not user:
                return {"error": "Utilisateur non trouvé."}, 404

            success = UserModel.update_user(user_id, username, email, role_id)
            if not success:
                return {"error": "Erreur lors de la mise à jour."}, 500

            return {"message": "Utilisateur mis à jour avec succès."}, 200

        except Exception as exc:
            print("[Service] update_user:", exc)
            return {"error": "Erreur serveur."}, 500

    @staticmethod
    def delete_user(user_id: int):
        """Supprime un utilisateur"""
        try:
            success = UserModel.delete_user(user_id)
            if not success:
                return {"error": "Utilisateur non trouvé."}, 404
            return {"message": "Utilisateur supprimé."}, 200
        except Exception as exc:
            print("[Service] delete_user:", exc)
            return {"error": "Erreur serveur."}, 500

    @staticmethod
    def get_roles_excluding_admin():
        """Retourne la liste des rôles en excluant l'admin (id=1)"""
        roles = RoleService.list_all_roles()
        return [r for r in roles if r.id != 1]
