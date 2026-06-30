from flask_wtf import FlaskForm
from wtforms.validators import DataRequired,EqualTo,Length,Email,ValidationError
from wtforms import fields
from core.models import User

def unique_user(form, field):
    exist = User.query.filter_by(username=field.data).count()
    if exist:
        raise ValidationError(field.gettext('User with that username already exists.'))

class RegistrationForm(FlaskForm):
    username = fields.StringField('Username',validators=[DataRequired(),unique_user, Length(min=2, max=20)])
    password = fields.PasswordField(label="Password",validators=[DataRequired(),Length(min=3)])
    confirm_password = fields.PasswordField(label="Confirm Password",validators=[DataRequired(),Length(min=3), EqualTo('password')])
    submit = fields.SubmitField('Register')

class LoginForm(FlaskForm):
    username = fields.StringField('Username',validators=[DataRequired()])
    password = fields.PasswordField(label="Password",validators=[DataRequired()])
    remember_me = fields.BooleanField('Remember Me')
    submit = fields.SubmitField('Login')
