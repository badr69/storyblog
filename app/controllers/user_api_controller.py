# from flask import request, jsonify
# from app.services.user_service import UserService
# from app.utils.security import sanitize_html, detect_sql_injection
#
#
# class UserApiController:
#
#     @staticmethod
#     def list_all_users():
#         users = UserService.list_all_users()
#         return jsonify([
#             {
#                 "id": u.id,
#                 "username": u.username,
#                 "email": u.email,
#                 "role_id": u.role_id
#             } for u in users
#         ])
#
#     @staticmethod
#     def get_user_by_id(user_id):
#         user = UserService.get_user_by_id(user_id)
#         if not user:
#             return jsonify({"error": "User not found"}), 404
#         return jsonify({
#             "id": user.id,
#             "username": user.username,
#             "email": user.email,
#             "role_id": user.role_id
#         })
#
#     @staticmethod
#     def create_user():
#         data = request.get_json()
#         username = sanitize_html(data.get("username"))
#         email = sanitize_html(data.get("email"))
#         password = sanitize_html(data.get("password"))
#         role_id = int(data.get("role_id", 2))  # par défaut rôle "user"
#
#         if detect_sql_injection(username) or detect_sql_injection(email):
#             return jsonify({"error": "Invalid input detected"}), 400
#
#         success = UserService.create_user(username, email, password, role_id)
#         if success:
#             return jsonify({"message": "User created successfully"}), 201
#         return jsonify({"error": "Error creating user"}), 500
#
#     @staticmethod
from flask import request, jsonify
from app.services.user_service import UserService
from app.utils.security import sanitize_html, detect_sql_injection


class UserApiController:

    @staticmethod
    def list_all_users():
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
        data = request.get_json()

        username = sanitize_html(data.get("username", ""))
        email = sanitize_html(data.get("email", ""))
        password = sanitize_html(data.get("password", ""))
        role_id = int(data.get("role_id", 2))  # par défaut rôle "user"

        if detect_sql_injection(username) or detect_sql_injection(email):
            return jsonify({"error": "Invalid input detected"}), 400

        # Appelle le service, qui renvoie un dict et un status
        result, status = UserService.create_user(username, email, password, role_id)
        return jsonify(result), status

    @staticmethod
    def update_user(user_id):
        data = request.get_json()

        username = sanitize_html(data.get("username", ""))
        email = sanitize_html(data.get("email", ""))
        role_id = int(data.get("role_id", 2))

        if detect_sql_injection(username) or detect_sql_injection(email):
            return jsonify({"error": "Invalid input detected"}), 400

        result, status = UserService.update_user(user_id, username, email, role_id)
        return jsonify(result), status

    @staticmethod
    def delete_user(user_id):
        result, status = UserService.delete_user(user_id)
        return jsonify(result), status


#     def update_user(user_id):
#         data = request.get_json()
#         username = sanitize_html(data.get("username"))
#         email = sanitize_html(data.get("email"))
#         role_id = int(data.get("role_id", 2))
#
#         if detect_sql_injection(username) or detect_sql_injection(email):
#             return jsonify({"error": "Invalid input detected"}), 400
#
#         success = UserService.update_user(user_id, username, email, role_id)
#         if success:
#             return jsonify({"message": "User updated successfully"})
#         return jsonify({"error": "User not found"}), 404
#
#     @staticmethod
#     def delete_user(user_id):
#         success = UserService.delete_user(user_id)
#         if success:
#             return jsonify({"message": "User deleted successfully"})
#         return jsonify({"error": "User not found"}), 404
