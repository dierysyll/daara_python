from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, DateField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Optional, NumberRange, Length


class ProgressionForm(FlaskForm):
    sourate = StringField("Sourate", validators=[DataRequired(), Length(max=100)])
    nombre_versets = IntegerField(
        "Nombre de versets", validators=[DataRequired(), NumberRange(min=0)]
    )
    date_evaluation = DateField("Date d'évaluation", validators=[Optional()])
    observations = TextAreaField("Observations", validators=[Optional()])
    # Choices remplies dynamiquement dans la vue, depuis la base de données
    talibe_matricule = SelectField("Talibé", validators=[DataRequired()])
    submit = SubmitField("Enregistrer")
