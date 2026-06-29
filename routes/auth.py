from flask_login import login_user
from flask_login import logout_user
from flask_login import login_required
from flask_login import current_user

from werkzeug.security import check_password_hash
from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import flash
from flask import url_for

from werkzeug.security import generate_password_hash

from models import db

from models.user import User

auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user:

            flash(
                "Username already exists!",
                "danger"
            )

            return redirect(url_for("auth.register"))

        existing_email = User.query.filter_by(
            email=email
        ).first()

        if existing_email:

            flash(
                "Email already exists!",
                "danger"
            )

            return redirect(url_for("auth.register"))

        hashed_password = generate_password_hash(
            password
        )

        new_user = User(

            username=username,

            email=email,

            password=hashed_password

        )

        db.session.add(new_user)

        db.session.commit()

        flash(

            "Registration Successful!",

            "success"

        )

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:

        return redirect(url_for("dashboard.dashboard_home"))

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            flash(
                "Login Successful!",
                "success"
            )

            return redirect(url_for("dashboard.dashboard_home"))

        flash(
            "Invalid Email or Password!",
            "danger"
        )

    return render_template("login.html")
@auth.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Logged Out Successfully!",
        "info"
    )

    return redirect(url_for("auth.login"))