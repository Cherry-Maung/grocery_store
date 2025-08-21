# main.py
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Database Setup
# Create an in-memory SQLite database for demonstration
engine = create_engine('sqlite:///:memory:')

# Define a base class for declarative models
Base = declarative_base()

# 2. Define a Model (Table Mapping)
class User(Base):
    __tablename__ = 'users'  # Table name in the database

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"

# 3. Create Tables
Base.metadata.create_all(engine)

# 4. Create a Session
Session = sessionmaker(bind=engine)
session = Session()

# 5. Perform Operations (CRUD)

# Create/Add Data
new_user_1 = User(name='Alice', email='alice@example.com')
new_user_2 = User(name='Bob', email='bob@example.com')
session.add_all([new_user_1, new_user_2])
session.commit() # Commit changes to the database

# Query Data
print("All users:")
for user in session.query(User).all():
    print(user)

print("\nUser named 'Alice':")
alice = session.query(User).filter_by(name='Alice').first()
print(alice)

print("\nUsers with email containing 'example':")
for user in session.query(User).filter(User.email.like('%example%')).all():
    print(user)

# Update Data
if alice:
    alice.email = 'alice.smith@example.com'
    session.commit()
    print(f"\nUpdated Alice: {session.query(User).filter_by(name='Alice').first()}")

# Delete Data
bob = session.query(User).filter_by(name='Bob').first()
if bob:
    session.delete(bob)
    session.commit()
    print("\nUsers after deleting Bob:")
    for user in session.query(User).all():
        print(user)

# Close the session
session.close()