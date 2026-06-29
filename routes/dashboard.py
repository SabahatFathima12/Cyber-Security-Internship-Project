from flask import Blueprint, render_template
from flask_login import login_required, current_user

from models.scan import Scan
from models.vulnerability import Vulnerability

dashboard = Blueprint(
    "dashboard",
    __name__
)


@dashboard.route("/dashboard")
@login_required
def dashboard_home():

    scans = Scan.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Scan.scan_date.desc()
    ).all()

    total_scans = len(scans)

    high = Vulnerability.query.filter_by(
        severity="High"
    ).count()

    medium = Vulnerability.query.filter_by(
        severity="Medium"
    ).count()

    low = Vulnerability.query.filter_by(
        severity="Low"
    ).count()

    return render_template(
        "dashboard.html",
        user=current_user,
        scans=scans,
        total_scans=total_scans,
        high=high,
        medium=medium,
        low=low
    )