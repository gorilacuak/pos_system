from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
import os

from ..models import Product, db  # Import db from models, not app

# Create Blueprint
product_bp = Blueprint("products", __name__, url_prefix="/products")

# Upload folder configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # current file's directory
UPLOAD_FOLDER = os.path.join(BASE_DIR, "..", "static")  # project-level static folder
UPLOAD_FOLDER = os.path.abspath(UPLOAD_FOLDER)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@product_bp.route("/")
def product_list():
    products = Product.query.all()
    return render_template("products/list.html", products=products)


@product_bp.route("/new", methods=["GET", "POST"])
def product_new():
    if request.method == "POST":
        name = request.form["product_name"]
        stock = request.form["stock"]
        price = request.form["price"]
        status = request.form["status"]

        image = request.files.get("image")
        filename = None
        if image:
            filename = secure_filename(image.filename)
            upload_path = os.path.join(current_app.root_path, "static", "uploads")
            os.makedirs(upload_path, exist_ok=True)
            image.save(os.path.join(upload_path, filename))

        new_product = Product(
            product_name=name,
            stock=stock,
            price=price,
            status=status,
            image_filename=filename
        )
        db.session.add(new_product)
        db.session.commit()

        flash("Product added successfully!", "success")
        return redirect(url_for("products.product_list"))

    return render_template("products/add.html")
