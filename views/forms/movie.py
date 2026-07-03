from flask_wtf import FlaskForm
from wtforms import fields, validators
from core.models import Category

def get_categories_choices():
    return [(str(c.id), c.name) for c in Category.query.order_by(Category.name).all()]

class MovieForm(FlaskForm):
    title = fields.StringField(
        label='Title',
        validators=[
            validators.DataRequired('Title is required'),
            validators.Length(min=3, max=100)
        ]
    )
    year = fields.IntegerField(
        label='Year',
        validators=[
            validators.DataRequired('Year is required'),
            validators.NumberRange(min=1888)
        ]
    )
    category = fields.SelectField(
        label='Category',
        validators=[
            validators.DataRequired('Category is required'),
        ],
        choices=get_categories_choices()
    )
    submit = fields.SubmitField(
        label='Submit',
    )