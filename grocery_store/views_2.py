"""
Routes and views for the flask application.
"""

from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
from .extensions import db
from .models.product import Product
from . import app


@app.route('/', methods=['GET', 'POST'])
def Add_product():
    if request.method == 'POST':
        # Handle POST request (e.g., creating a new user)
        pname = request.form['pname']
        um = request.form['um']
        ppu = request.form['ppu']
        new_product = Product(product_name=pname, unit=um, price_per_unit=ppu)
        with app.app_context():
            db.session.add(new_product)
            db.session.commit()
        return redirect(url_for('Add_product'))

    else:
        #Handle GET request (e.g., displaying all users)
        #with app.app_context():
        products = Product.query.all()
        print(products)
        return render_template('index_product.html', products=products)



#Query users
#with app.app_context():
 #  products = Product.query.all()

if __name__ == '__main__':
    app.run(debug=True)