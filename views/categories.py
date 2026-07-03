from http import HTTPStatus
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import IntegrityError,DatabaseError
from werkzeug.exceptions import BadRequest, NotFound, InternalServerError
from core.models import db,Category
from  views.forms.category import CategoryForm

categories_app = Blueprint('categories', __name__, url_prefix='/categories')

@categories_app.route('/', endpoint='list')
def get_categories():
    return render_template(
        "categories/list.html",
        categories = Category.query.order_by(Category.id).all()
    )

@categories_app.get('/<int:category_id>', endpoint='detail')
def get_category_by_id(category_id):
    category = Category.query.get_or_404(category_id, description='Category details')
    return render_template(
        "categories/details.html",
        category = category,
    )
@categories_app.route('/add/', endpoint='add', methods=['GET', 'POST'])
@login_required
def create_category():
    form = CategoryForm()
    templates = 'categories/add.html'
    if request.method == 'GET':
        return render_template(templates, form=form)

    if not form.validate_on_submit():
        return (render_template(templates, form=form), HTTPStatus.BAD_REQUEST)

    category = Category(
        name=form.name.data,
        description=form.description.data,
    )
    db.session.add(category)
    try:
        db.session.commit()
    except BadRequest:
        raise BadRequest('Category already exists')
    except DatabaseError:
        raise InternalServerError('Category already exists')

    flash('Category successfully created', 'success')

    url = url_for('categories_app.details', category_id=category.id)

    return redirect(url)

@categories_app.route('/<int:category_id>/movies/', endpoint='category_movies')
def get_category_movies(category_id:int):
    category: Category = (db.session.query(Category).filter(
        Category.id == category_id).options(selectinload(
        Category.movies)).one_or_404(description='Category details')
                          )
    return render_template(
        "categories/category-movies.html",
        category = category,
        movies = category.movies,
    )

@categories_app.route('/<int:category_id>/delete/', endpoint='delete', methods=['GET', 'POST'])
@login_required
def delete_category(category_id:int):
    category: Category = Category.query.get_or_404(category_id, description='Category details')
    if request.method == 'GET':
        return render_template(
            "categories/delete.html",
            category = category,
        )

    flash('Category successfully deleted', 'success')

    db.session.delete(category)
    db.session.commit()

    url = url_for('categories_app.list')
    return redirect(url)