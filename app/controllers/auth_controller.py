from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from app.models.user_model import UserModel



class AuthController:

    @staticmethod
    def login():
        if request.method == "POST":
            email = request.form.get("email")
            password = request.form.get("password")

            user = UserModel.authenticate(email, password)
            if user:
                login_user(user)
                flash("Connexion réussie ✅", "success")
                return redirect(url_for("post.list_posts"))
            else:
                flash("Email ou mot de passe incorrect ❌", "danger")

        return render_template("auth/login.html")

    @staticmethod
    @login_required
    def logout():
        logout_user()
        flash("Déconnexion réussie ✅", "success")
        return redirect(url_for("auth.login"))
