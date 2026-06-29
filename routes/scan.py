from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
import validators

from models import db
from models.scan import Scan

scan = Blueprint("scan", __name__)


@scan.route("/new_scan", methods=["GET", "POST"])
@login_required
def new_scan():

    if request.method == "POST":

        target_url = request.form["target_url"].strip()

        if not validators.url(target_url):

            flash("Please enter a valid URL.", "danger")
            return redirect(url_for("scan.new_scan"))

        new_scan = Scan(
            target_url=target_url,
            status="Pending",
            user_id=current_user.id
        )

        db.session.add(new_scan)
        db.session.commit()

        flash("Scan Created Successfully!", "success")

        return redirect(url_for("dashboard.dashboard_home"))

    return render_template("new_scan.html")


@scan.route("/history")
@login_required
def history():

    scans = Scan.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Scan.scan_date.desc()
    ).all()

    return render_template(
        "history.html",
        scans=scans
    )


@scan.route("/delete_scan/<int:id>")
@login_required
def delete_scan(id):

    scan = Scan.query.get_or_404(id)

    if scan.user_id != current_user.id:

        flash("Unauthorized Action!", "danger")
        return redirect(url_for("scan.history"))

    db.session.delete(scan)
    db.session.commit()

    flash("Scan Deleted Successfully!", "success")

    return redirect(url_for("scan.history"))