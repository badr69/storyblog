# TODO: Importation des dépendances
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo


# TODO: Base Form
class AuthForm(FlaskForm):
    email = StringField("Email", validators=[
        DataRequired(message="Email address is required"),
        Email(message="Email is not valid")
    ])
    password = PasswordField("Password", validators=[
        DataRequired(message="Password is required"),
        Length(min=4, max=25)
    ])

# TODO: Register Form
class RegisterForm(AuthForm):
    username = StringField("Username", validators=[
        DataRequired(message="Username required"),
        Length(min=3, max=25, message="Le nom d'utilisateur doit avoir entre 3 et 25 caractères")
    ])

    confirm_password = PasswordField("Confirmer le mot de passe", validators=[
        DataRequired(), EqualTo('password', message="Les mots de passe doivent correspondre")
    ])
    submit = SubmitField("Submit")

# TODO: Login Form
class LoginForm(AuthForm):
    submit = SubmitField("Login")

# TODO: Logout Form
class LogoutForm(FlaskForm):
    submit = SubmitField("Logout")