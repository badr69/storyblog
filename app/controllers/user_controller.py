from flask import render_template, redirect, url_for, flash, request
from app.forms.user_forms import UpdateUserForm, CreateUserForm
from app.services.user_service import UserService


class UserController:

    @staticmethod
    def list_all_users():
        """Affiche la liste des utilisateurs"""
        users = UserService.list_all_users()
        return render_template('user/list_all_users.html', users=users)

    @staticmethod
    def get_user_by_id(user_id):
        """Récupère un utilisateur par son ID via le service métier"""
        try:
            user = UserService.get_user_by_id(user_id)
            if not user:
                flash(f"Utilisateur avec ID {user_id} non trouvé.", "warning")
            return user
        except Exception as e:
            print(f"[UserController] get_user_by_id error: {e}")
            flash("Une erreur est survenue lors de la récupération de l'utilisateur.", "danger")
            return None

    @staticmethod
    def create_user():
        """Crée un utilisateur via formulaire"""
        form = CreateUserForm()
        roles = UserService.get_roles_excluding_admin()
        form.role_name.choices = [(str(r.id), r.name) for r in roles]

        if form.validate_on_submit():
            username = form.username.data
            email = form.email.data
            password = form.password.data
            role_id = int(form.role_name.data)

            result, status = UserService.create_user(username, email, password, role_id)
            if status in (200, 201):
                flash(result["message"], "success")
                return redirect(url_for("user.list_all_users"))
            else:
                flash(result["error"], "danger")
        return render_template("user/create_user.html", form=form)

    @staticmethod
    def update_user(user_id):
        """Met à jour un utilisateur via formulaire"""
        form = UpdateUserForm()
        user = UserService.get_user_by_id(user_id)
        if not user:
            flash("Utilisateur non trouvé", "danger")
            return redirect(url_for("user.list_all_users"))

        roles = UserService.get_roles_excluding_admin()
        form.role_name.choices = [(str(r.id), r.name) for r in roles]

        if form.validate_on_submit():
            username = form.username.data
            email = form.email.data
            role_id = int(form.role_name.data)

            result, status = UserService.update_user(user_id, username, email, role_id)
            if status == 200:
                flash(result["message"], "success")
                return redirect(url_for("user.list_all_users"))
            else:
                flash(result["error"], "danger")

        # Pré-remplir formulaire GET
        if request.method == "GET":
            form.username.data = user.username
            form.email.data = user.email
            form.role_name.data = str(user.role_id)

        return render_template("user/update_user.html", form=form, user=user)

    @staticmethod
    def delete_user(user_id):
        """Supprime un utilisateur"""
        result, status = UserService.delete_user(user_id)
        if status == 200:
            flash(result["message"], "success")
        else:
            flash(result["error"], "danger")
        return redirect(url_for('user.list_all_users'))
