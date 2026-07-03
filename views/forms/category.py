from flask_wtf import FlaskForm
from wtforms import fields, validators

class CategoryForm(FlaskForm):
    name = fields.StringField(
        label='Category Name',
        validators=[
            validators.DataRequired(),
            validators.Length(min=4, max=20)
        ])

    description=fields.TextAreaField(
            label='Category Description',
            validators=[
                validators.DataRequired(),
                validators.Length(min=4, max=20)
            ]
        )
    submit = fields.SubmitField(
        label='Create',
    )