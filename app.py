from flask import Flask, redirect
from flask_login import LoginManager

from config import Config

# Database
from models import db
from models.user import User
from models.scan import Scan
from models.vulnerability import Vulnerability

# Blueprints
from routes.auth import auth
from routes.dashboard import dashboard
from routes.scan import scan

# ---------------------------------------
# Create Flask Application
# ---------------------------------------

app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)

# Initialize Database
db.init_app(app)

# ---------------------------------------
# Flask Login Configuration
# ---------------------------------------

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "auth.login"

login_manager.login_message = "Please login first."

login_manager.login_message_category = "warning"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------------------------------
# Register Blueprints
# ---------------------------------------

app.register_blueprint(auth)

app.register_blueprint(dashboard)

app.register_blueprint(scan)

# ---------------------------------------
# Home Route
# ---------------------------------------

@app.route("/")
def home():
    return redirect("/login")


# ---------------------------------------
# Create Database Tables
# ---------------------------------------

with app.app_context():

    db.create_all()

    print("✅ Database initialized successfully!")

# ---------------------------------------
# Run Application
# ---------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )