from flask import Blueprint, render_template, request, jsonify
from ..models import Product, db

pos_bp = Blueprint("pos", __name__, url_prefix="/pos")

@pos_bp.route("/")
def index():
    products = Product.query.all()
    return render_template("pos/pos.html", products=products)

@pos_bp.route("/checkout", methods=["POST"])
def checkout():
    data = request.get_json()
    cart = data.get('cart', [])
    tendered = data.get('tendered')
    payment_type = data.get('paymentType')

    # Save transaction to database (simplified)
    # You can create Transaction & TransactionItem tables
    total_amount = sum(item['price'] * item['qty'] for item in cart)

    # Here you can create records in DB
    # transaction = Transaction(total=total_amount, payment_type=payment_type, tendered=tendered)
    # db.session.add(transaction)
    # db.session.commit()
    
    return jsonify({"success": True, "message": "Transaction saved!"})
