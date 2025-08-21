# models/user.py
from sqlalchemy import Column, Integer, String
from .base import Base # Assuming 'base.py' is in the parent directory or a sibling in a 'models' package

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)