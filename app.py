from flask import Flask, redirect

from flask_login import (
    LoginManager,
    login_required,
    current_user
)

from config import Config

from models import db

# Import Models
from models.user import User
from models.scan import Scan
from models.vulnerability import Vulnerability

# Import Authentication Blueprint
from routes.auth import auth

# ----------------------------------------
# Create Flask App
# ----------------------------------------

app = Flask(__name__)

app.config.from_object(Config)

# ----------------------------------------
# Initialize Database
# ----------------------------------------

db.init_app(app)

# ----------------------------------------
# Flask-Login Configuration
# ----------------------------------------

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "auth.login"

login_manager.login_message = "Please login first."

login_manager.login_message_category = "warning"


@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))


# ----------------------------------------
# Register Blueprints
# ----------------------------------------

app.register_blueprint(auth)

# ----------------------------------------
# Home Route
# ----------------------------------------

@app.route("/")
def home():

    return redirect("/login")


# ----------------------------------------
# Dashboard
# ----------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():

    return f"""
    <h1>Welcome {current_user.username}</h1>

    <h3>Smart Web Application Vulnerability Scanner</h3>

    <p>Authentication System Completed Successfully</p>

    <hr>

    <h4>Upcoming Modules</h4>

    <ul>

        <li>Website Scanner</li>

        <li>Vulnerability Detection</li>

        <li>Reports</li>

        <li>Dashboard Analytics</li>

    </ul>

    <br>

    <a href="/logout">

        Logout

    </a>
    """


# ----------------------------------------
# Create Database Tables
# ----------------------------------------

with app.app_context():

    db.create_all()

    print("✅ Database initialized successfully!")

# ----------------------------------------
# Run Application
# ----------------------------------------

if __name__ == "__main__":

    app.run(debug=True)