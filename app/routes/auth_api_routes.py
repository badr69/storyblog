from flask import Blueprint
from app.controllers.auth_api_controller import AuthApiController

auth_api_bp = Blueprint("auth_api", __name__, url_prefix="/api/auth")

auth_api_bp.add_url_rule(
    "/register",
    view_func=AuthApiController.register_api,
    methods=["GET", "POST"])

auth_api_bp.add_url_rule(
    "/login",
    view_func=AuthApiController.login_api,
    methods=["POST"])

auth_api_bp.add_url_rule(
    "/logout",
    view_func=AuthApiController.logout_api,
    methods=["POST"])

