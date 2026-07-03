import logging
from http import HTTPStatus
from flask import render_template, request, redirect, url_for,flash,Blueprint
from flask_login import login_user,logout_user,login_required,current_user

from sqlalchemy.exc import DatabaseError
from werkzeug.exceptions import InternalServerError
from core.helpers import is_safe_url
from core.models import User, db
from views.forms.auth import RegistrationForm, LoginForm

log = logging.getLogger(__name__)
auth_app = Blueprint('auth_app', __name__)

@auth_app.route('/register', methods=['GET', 'POST'], endpoint='register')
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    form = RegistrationForm()
    if request.method == 'GET':
        return render_template('auth/register.html', form=form
                               )

    if not form.validate_on_submit():
        return (render_template('auth/register.html', form=form),
                               HTTPStatus.BAD_REQUEST)
    user = User(form.username.data)
    user.set_password(form.password.data)
    db.session.add(user)
    try :
        db.session.commit()
    except DatabaseError :
        log.exception('Database error')
        raise InternalServerError("Database error")

    login_user(user)
    flash('Congratulations, you are now a registered user!', 'success')
    return redirect(url_for('index'))



@auth_app.route('/logout', endpoint='logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out!', 'info')
    return redirect(url_for('index'))