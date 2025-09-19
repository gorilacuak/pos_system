from .app import app,db
from .models import User, Product

with app.app_context():   # ensure app context is active
    db.create_all()
    print("Database and tables created successfully!")

