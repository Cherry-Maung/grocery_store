# app.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Import all your model modules to register them with Base.metadata
from models.user import User
from models.product import Product
from models.base import Base # Import Base to access metadata

engine = create_engine('sqlite:///mydatabase.db')
Base.metadata.create_all(engine) # Creates tables for all imported models

Session = sessionmaker(bind=engine)
session = Session()

# Now you can use your models
new_user = User(name='Alice', email='alice@example.com')
session.add(new_user)
session.commit()