from werkzeug.security import generate_password_hash, check_password_hash
from app.models.user_model import UserModel

class AuthService:

    @staticmethod
    def register_user(username: str, email: str, password: str):
        """Inscription d'un utilisateur avec logique métier"""
        try:
            # Vérification métier : email unique
            if UserModel.get_by_email(email):
                return {"error": "Email déjà utilisé."}, 400

            # Hashage du mot de passe pour sécurité
            hashed_password = generate_password_hash(password, method="scrypt")

            # Création utilisateur via modèle
            success = UserModel.create_user(username, email, hashed_password, role_id=2)  # role_id=2 = user
            if not success:
                return {"error": "Erreur lors de la création de l'utilisateur."}, 500

            return {"message": "Utilisateur créé avec succès."}, 201

        except Exception as exc:
            print("[AuthService.register_user]", exc)
            return {"error": "Erreur serveur."}, 500

    @staticmethod
    def login_user(email: str, password: str):
        """Connexion utilisateur avec vérification du mot de passe"""
        try:
            user = UserModel.get_by_email(email)
            if not user:
                return {"error": "Email ou mot de passe incorrect."}, 401

            if not check_password_hash(user.password_hash, password):
                return {"error": "Email ou mot de passe incorrect."}, 401

            return user, 200  # retourne objet user si succès

        except Exception as exc:
            print("[AuthService.login_user]", exc)
            return {"error": "Erreur serveur."}, 500
