# models/product.py
from grocery_store.extensions import db

class Product(db.Model):
    __tablename__ = "product"

    product_id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(80), unique=True, nullable=False)
    unit = db.Column(db.Integer, unique=True, nullable=False)
    price_per_unit = db.Column(db.Double, unique=True, nullable=False)

    def __repr__(self):
            return f'<Product: {self.product_name}>'