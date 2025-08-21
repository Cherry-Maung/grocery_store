from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import CSRFProtect
from .extensions import db
from .models.product import Product


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Juniormg$123@localhost/grocery_store'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY']='SuperSecretKey'

db.init_app(app)

with app.app_context():
    db.create_all()

from grocery_store import views
