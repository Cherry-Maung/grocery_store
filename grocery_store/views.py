"""
Routes and views for the flask application.
"""

from datetime import datetime
from flask import Flask, flash, render_template, request, redirect, url_for
from flask_sqlalchemy import session
from flask_wtf import FlaskForm
from wtforms import DecimalField, StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email
from .extensions import db
from .models.product import Product
from . import app

@app.route('/')
def index():
    return render_template('index_product.html')

@app.route('/', methods=['POST', 'GET'])
def Add_product():
    if request.method == 'POST':
        pname = request.form['pname']
        um = request.form['um']
        ppu = request.form['ppu']
        new_product = Product(product_name=pname, unit=um, price_per_unit=ppu)
        with app.app_context():
            db.session.add(new_product)
            try:
                db.session.commit()
            except:
                db.session.rollback()
            return redirect(url_for('display_products', display_products= new_product))

    else:
        return render_template('index_product.html')


@app.route('/display_products') # This route handles the button click
def display_products():
    all_products = Product.query.all()# Example: fetch all users   
    return render_template('display_products.html', display_products = all_products) # Pass results to a new template

@app.route('/delete/<int:product_id>')
def delete(product_id):
    product_to_delete = Product.query.get_or_404(product_id)
    try:
        db.session.delete(product_to_delete)
        db.session.commit()
        return redirect('/display_products')
    except:
        return "There was a problem deleting that product!!"

class ProductForm(FlaskForm):
    product_id = IntegerField('Product ID:')
    product_name = StringField('Product Name:', validators=[DataRequired()])
    unit = IntegerField('Unit:', validators=[DataRequired()])
    price_per_unit = DecimalField('Price Per Unit:', validators=[DataRequired()])
    submit = SubmitField('Submit')

@app.route('/pd/<int:product_id>', methods=['GET', 'POST'])
def get_product(product_id):
    pd = Product.query.get_or_404(product_id)
    return render_template('P_Details.html', form = pd, pageTitle= 'Product Details', legend='Product Detail')
    

@app.route('/update/<int:product_id>', methods=['GET', 'POST'])
def update_product(product_id):
    pd = Product.query.get_or_404(product_id)
    form = ProductForm()

    if form.validate_on_submit():
        pd.product_id = form.product_id.data
        pd.product_name = form.product_name.data
        pd.unit = form.unit.data
        pd.price_per_unit = form.price_per_unit.data
        db.session.commit()
        return redirect(url_for('get_product', product_id = pd.product_id))
    form.product_id.data = pd.product_id
    form.product_name.data = pd.product_name
    form.unit.data = pd.unit
    form.price_per_unit.data = pd.price_per_unit
    return render_template('update.html', form = form, pageTitle= 'Update Product', legend='Update a Product')
    
if __name__ == '__main__':
    app.run(debug=True)