from flask import render_template, url_for, redirect, flash
from app.forms.role_forms import CreateRoleForm, UpdateRoleForm
from app.services.role_service import RoleService
from app.utils.security import sanitize_html, detect_sql_injection


class RoleController:

    @staticmethod
    def list_all_roles():
        """Affiche tous les rôles"""
        roles = RoleService.list_all_roles()
        return render_template("role/list_all_roles.html", roles=roles)

    @staticmethod
    def get_role_by_id(role_id):
        """Affiche un rôle spécifique"""
        role = RoleService.get_role_by_id(role_id)
        if not role:
            flash("Rôle non trouvé", "warning")
            return redirect(url_for("role.list_all_roles"))
        return render_template("role/role_detail.html", role=role)

    @staticmethod
    def create_role():
        """Création d’un rôle via formulaire"""
        form = CreateRoleForm()
        if form.validate_on_submit():
            name = sanitize_html(form.name.data)

            # TODO: Détecter injection SQL avant d’envoyer au service
            if detect_sql_injection(name):
                flash("Entrée invalide détectée.", "danger")
                return render_template("role/create_role.html", form=form)

            # Appel du service métier
            success = RoleService.create_role(name)
            if success:
                flash("Rôle créé avec succès", "success")
                return redirect(url_for("role.list_all_roles"))
            else:
                flash("Erreur lors de la création du rôle", "danger")

        return render_template("role/create_role.html", form=form)

    @staticmethod
    def update_role(role_id):
        """Mise à jour d’un rôle via formulaire"""
        role = RoleService.get_role_by_id(role_id)
        if not role:
            flash("Rôle non trouvé", "warning")
            return redirect(url_for("role.list_all_roles"))

        form = UpdateRoleForm(obj=role)
        if form.validate_on_submit():
            name = sanitize_html(form.name.data)

            # TODO: Détecter injection SQL avant d’envoyer au service
            if detect_sql_injection(name):
                flash("Entrée invalide détectée.", "danger")
                return render_template("role/update_role.html", form=form, role=role)

            # Appel du service métier
            success = RoleService.update_role(role_id, name)
            if success:
                flash("Rôle mis à jour avec succès", "success")
                return redirect(url_for("role.list_all_roles"))
            else:
                flash("Erreur lors de la mise à jour du rôle", "danger")

        return render_template("role/update_role.html", form=form, role=role)

    @staticmethod
    def delete_role(role_id):
        """Supprime un rôle via le service"""
        role = RoleService.get_role_by_id(role_id)
        if not role:
            flash("Rôle non trouvé", "warning")
            return redirect(url_for("role.list_all_roles"))

        # Le service gère la logique métier (empêche suppression admin)
        success = RoleService.delete_role(role_id)
        if success:
            flash("Rôle supprimé avec succès", "success")
        else:
            flash("Impossible de supprimer ce rôle (admin ou erreur)", "danger")

        return redirect(url_for("role.list_all_roles"))
