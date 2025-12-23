from flask import Blueprint, render_template
from app.forms.auth_forms import LogoutForm
from flask_login import login_required, current_user
from app.utils.decorators import roles_required

dash_bp = Blueprint('dash', __name__, url_prefix='/dash')
admin_bp = Blueprint('admin', __name__, url_prefix="/admin")
user_bp = Blueprint('user', __name__, url_prefix="/user")

@dash_bp.route('/admin_dash')
@login_required
def admin_dash():
    form = LogoutForm()
    role = current_user.role if current_user else None
    return render_template('dash/admin_dash.html', form=form, role=role)

@dash_bp.route('/user_dash')
@login_required
@roles_required("user", "admin")
def user_dash():
    form = LogoutForm()
    role = current_user.role if current_user else None
    return render_template('dash/user_dash.html', form=form, role=role)
