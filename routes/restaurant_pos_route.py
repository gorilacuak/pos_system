from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..models import db, Order, OrderItem, Product

restaurant_bp = Blueprint("restaurant", __name__, url_prefix="/restaurant")

# Show all tables and their orders
@restaurant_bp.route("/")
def restaurant_home():
    orders = Order.query.filter_by(status="open").all()
    return render_template("restaurant/home.html", orders=orders)

# Create new order for a table
@restaurant_bp.route("/new", methods=["POST"])
def new_order():
    table_number = request.form.get("table_number")
    order = Order(table_number=table_number)
    db.session.add(order)
    db.session.commit()
    flash(f"Order started for Table {table_number}", "success")
    return redirect(url_for("restaurant.manage_order", order_id=order.id))

# Manage an order (add products)
@restaurant_bp.route("/order/<int:order_id>", methods=["GET", "POST"])
def manage_order(order_id):
    order = Order.query.get_or_404(order_id)
    products = Product.query.all()

    if request.method == "POST":
        product_id = request.form.get("product_id")
        quantity = int(request.form.get("quantity", 1))
        product = Product.query.get(product_id)

        order_item = OrderItem(order_id=order.id, product_id=product.id,
                               quantity=quantity, price=product.price)
        db.session.add(order_item)
        db.session.commit()
        flash(f"Added {quantity} x {product.product_name} to Table {order.table_number}", "success")

    return render_template("restaurant/manage_order.html", order=order, products=products)

# Checkout a table
@restaurant_bp.route("/checkout/<int:order_id>", methods=["POST"])
def checkout(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = "paid"
    db.session.commit()
    flash(f"Table {order.table_number} has paid!", "success")
    return redirect(url_for("restaurant.restaurant_home"))
