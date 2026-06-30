from flask_login import UserMixin
from sqlalchemy import Column, String
from werkzeug.security import generate_password_hash, check_password_hash
from .database import db

class User(db.Model, UserMixin):
    def __init__(self, id, username:str):
        self.username = username

    username = Column(String(20), unique=True, nullable=False,index=True)
    password_hash = Column(String(60), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)