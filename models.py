from datetime import datetime
from .extensions import db

# --- USERS TABLE ---
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # store hashed password
    role = db.Column(db.String(50), default="cashier")    # admin / cashier
    status = db.Column(db.Integer, default=1)             # 1-active, 0-inactive

    def __repr__(self):
        return f"<User {self.username}>"

# --- PRODUCTS TABLE ---
class Product(db.Model):
    __tablename__ = "products"
   
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), nullable=False, default="active")  # active/inactive
    image_filename = db.Column(db.String(200))  # store image path

    def __repr__(self):
        return f"<Product {self.name} - {self.price}>"
    
class Order(db.Model):
    __tablename__ = "orders"
    id = db.Column(db.Integer, primary_key=True)
    table_number = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(10), default="open")  # open / paid
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    items = db.relationship("OrderItem", backref="order", lazy=True)

class OrderItem(db.Model):
    __tablename__ = "order_items"
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
