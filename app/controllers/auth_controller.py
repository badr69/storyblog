from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_user
from app.forms.auth_forms import LoginForm, RegisterForm
from app.services.auth_service import AuthService
from app.utils.security import sanitize_html, detect_sql_injection


class AuthController:

    @staticmethod
    def register():
        """Inscription d'un utilisateur"""
        form = RegisterForm()
        if form.validate_on_submit():
            # Nettoyage input pour éviter XSS
            username = sanitize_html(form.username.data)
            email = sanitize_html(form.email.data)
            password = sanitize_html(form.password.data)


            if detect_sql_injection(username) or detect_sql_injection(email):
                flash("Entrée invalide détectée.", "danger")
                return render_template("auth/register.html", form=form)

            # Appel du service métier pour création utilisateur
            result, status = AuthService.register_user(username, email, password)
            if status == 201:
                flash("Inscription réussie !", "success")
                return redirect(url_for("auth.login"))
            else:
                flash(result.get("error", "Erreur lors de l'inscription"), "danger")

        # Affichage formulaire si GET ou erreurs
        return render_template("auth/register.html", form=form)

    @staticmethod
    def login():
        """Connexion d'un utilisateur"""
        form = LoginForm()
        if form.validate_on_submit():
            email = sanitize_html(form.email.data)
            password = sanitize_html(form.password.data)

            if detect_sql_injection(email):
                flash("Entrée invalide détectée.", "danger")
                return render_template("auth/login.html", form=form)

            # Appel service métier pour vérification credentials
            user, status = AuthService.login_user(email, password)
            if status == 200:
                login_user(user)# ⚡ <-- indique à Flask-Login que l'utilisateur est connecté
                print("is_authenticated:", user.is_authenticated)
                flash("Connexion réussie !", "success")
                return redirect(url_for("dash.user_dash"))
            else:
                flash(user.get("error", "Erreur de connexion"), "danger")

        return render_template("auth/login.html", form=form)

    @staticmethod
    def logout():
        """Déconnexion de l'utilisateur"""
        session.clear()
        flash("Déconnexion réussie.", "success")
        return redirect(url_for("auth.login"))
