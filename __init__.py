import os
import webbrowser
import threading
from flask import Flask, app, render_template, request, redirect, url_for, session, flash
from .extensions import db, bcrypt
from .models import User, Product
from .routes.login_route import login_bp
from .routes.config_route import config_bp
from .routes.product_route import product_bp
from .routes.pos_route import pos_bp
from .routes.restaurant_pos_route import restaurant_bp


def create_app():

    app = Flask(__name__)
    app.secret_key = "Admin@2024"

    # -------------------------
    # Paths relative to this package
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DB_PATH = os.path.join(BASE_DIR, "instance", "pos.db")

    # Ensure instance folder exists
    os.makedirs(os.path.join(BASE_DIR, "instance"), exist_ok=True)

    # SQLite configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}?check_same_thread=False"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # -------------------------
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)

    # Config file inside package
    app.config["CONFIG_FILE"] = os.path.join(BASE_DIR, "configuration.json")

    app.register_blueprint(login_bp,url_prefix="/login")  # <-- login
    app.register_blueprint(config_bp, url_prefix="/config")
    app.register_blueprint(product_bp, url_prefix="/products")
    app.register_blueprint(pos_bp, url_prefix="/pos")
    app.register_blueprint(restaurant_bp, url_prefix="/restaurant")

    # -------------------------
    # Home page (requires login)
    @app.route("/")
    def home():
        if "user_id" not in session:
            return redirect(url_for("login.login"))  # <-- use blueprint prefix
        return render_template("home.html", username=session["username"])
    # -------------------------

    
    # CLI / runtime setup
    with app.app_context():
        db.create_all()

    return app


def open_browser():
    webbrowser.open_new("http://localhost:5000/")


if __name__ == "__main__":
    app = create_app()
    #threading.Timer(1, open_browser).start()
    app.run(debug=True, use_reloader=False, host="0.0.0.0", port=5000)

    
