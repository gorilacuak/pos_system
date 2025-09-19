import json
import os
from sqlalchemy.exc import OperationalError
from flask import Blueprint, render_template, request, flash, redirect, url_for
from ..models import User, db

config_bp = Blueprint("config", __name__, template_folder="templates")

CONFIG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "configuration.json")


# Load configuration from file
def load_config():
    if not os.path.exists(CONFIG_FILE):
        default_config = {
            "store_name": "SR Store",
            "currency": "RM",
            "tax_rate": "0.00",
            "receipt_footer": "Thank you for shopping!"
        }
        with open(CONFIG_FILE, "w") as f:
            json.dump(default_config, f, indent=4)
        return default_config

    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


# Save configuration to file
def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)


# Route to show and update configuration
@config_bp.route("/", methods=["GET", "POST"])
def configuration():
    # Load config
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            config = json.load(f)
    else:
        config = {}

    if request.method == "POST":
        if "save_user" in request.form:  # Add user form
            username = request.form["username"]
            role = request.form["role"]
            password = request.form["password"]  # hash in real app
            new_user = User(username=username, role=role, password=password)
            try:
                db.session.add(new_user)
                db.session.commit()
                flash("User added successfully!", "success")
            except OperationalError:
                db.session.rollback()
                flash("Database is busy, please try again.", "danger")
            finally:
                db.session.close()

            return redirect(url_for("config.configuration"))

        elif "save_config" in request.form:  # Save configuration form
            config["store_name"] = request.form["store_name"]
            config["currency"] = request.form["currency"]
            config["tax_rate"] = request.form["tax_rate"]
            config["receipt_footer"] = request.form["receipt_footer"]

            with open(CONFIG_FILE, "w") as f:
                json.dump(config, f, indent=4)
            flash("Configuration saved!", "success")

            return redirect(url_for("config.configuration"))

    users = User.query.all()
    return render_template("configuration.html", users=users, config=config)
