from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from ..models import db, User  # Adjust if your User model is elsewhere
from werkzeug.security import check_password_hash

# Create Blueprint
login_bp = Blueprint("login", __name__, url_prefix="/login")

@login_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # Find user in DB
        user = User.query.filter_by(username=username).first()
        
        #if user and check_password_hash(user.password, password):
        if user and password == user.password:
            # Save login state in session
            session["user_id"] = user.id
            session["username"] = user.username
            flash("Login successful!", "success")
            return redirect(url_for("home"))  # redirect to your home route
        else:
            flash("Invalid username or password", "danger")
            return redirect(url_for("login.login"))

    # Renders templates/login/login.html
    return render_template("login/login.html")


@login_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login.login"))
