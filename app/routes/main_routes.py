# TODO: Importation des dépendances
from flask import Blueprint, render_template, redirect, url_for, flash
from app.forms.contact_forms import ContactForm
from app.forms.auth_forms import LoginForm
from app.utils.decorators import roles_required


main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/contact')
def contact():
    form = ContactForm()
    return render_template("contact.html", form=form)

@main_bp.route("/login")
def login():
    form = LoginForm()
    return render_template("auth/login.html", form=form)

# @main_bp.route("/admin_dash")
# @roles_required("admin")
# def admin_dash():
#     return render_template("dash/admin_dash.html")


# @main_bp.route("/animal_click", methods=["GET", "POST"])
# @roles_required("admin")
# def animal_click():
#     return render_template("/animal_click.html")