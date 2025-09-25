# TODO: Importation des dépendances
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length


# TODO: Create Post Form
class CreatePostForm(FlaskForm):
    title = StringField(
        "Titre",
        validators=[
            DataRequired(message="Le titre est obligatoire"),
            Length(min=3, max=200, message="Le titre doit contenir entre 3 et 200 caractères")
        ]
    )
    content = TextAreaField(
        "Contenu",
        validators=[
            DataRequired(message="Le contenu est obligatoire"),
            Length(min=10, message="Le contenu doit avoir au moins 10 caractères")
        ]
    )
    status = SelectField(
        "Statut",
        choices=[("draft", "Brouillon"), ("published", "Publié")],
        default="draft",
        validators=[DataRequired()]
    )
    submit = SubmitField("Créer le post")

# TODO: Updqte Post Form
class UpdatePostForm(FlaskForm):
    title = StringField(
        "Titre",
        validators=[
            DataRequired(message="Le titre est obligatoire"),
            Length(min=3, max=200)
        ]
    )
    content = TextAreaField(
        "Contenu",
        validators=[
            DataRequired(message="Le contenu est obligatoire"),
            Length(min=10)
        ]
    )
    status = SelectField(
        "Statut",
        choices=[("draft", "Brouillon"), ("published", "Publié")],
        validators=[DataRequired()]
    )
    submit = SubmitField("Mettre à jour le post")

# TODO: Delete Post Form
class DeletePostForm(FlaskForm):
    submit = SubmitField("Supprimer")



