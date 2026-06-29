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

    # -----------------------------------------
    # User's Scans
    # -----------------------------------------

    scans = Scan.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Scan.scan_date.desc()
    ).all()

    total_scans = len(scans)

    # -----------------------------------------
    # Latest Scan
    # -----------------------------------------

    latest_scan = None

    if scans:
        latest_scan = scans[0]

    # -----------------------------------------
    # Get Scan IDs
    # -----------------------------------------

    scan_ids = [scan.id for scan in scans]

    # -----------------------------------------
    # Initialize Statistics
    # -----------------------------------------

    total_vulnerabilities = 0

    critical = 0

    high = 0

    medium = 0

    low = 0

    info = 0

    # -----------------------------------------
    # Count Vulnerabilities
    # -----------------------------------------

    if scan_ids:

        vulnerabilities = Vulnerability.query.filter(
            Vulnerability.scan_id.in_(scan_ids)
        ).all()

        total_vulnerabilities = len(vulnerabilities)

        for vuln in vulnerabilities:

            severity = vuln.severity.lower()

            if severity == "critical":
                critical += 1

            elif severity == "high":
                high += 1

            elif severity == "medium":
                medium += 1

            elif severity == "low":
                low += 1

            else:
                info += 1

    # -----------------------------------------
    # Render Dashboard
    # -----------------------------------------

    return render_template(

        "dashboard.html",

        user=current_user,

        scans=scans,

        latest_scan=latest_scan,

        total_scans=total_scans,

        total_vulnerabilities=total_vulnerabilities,

        critical=critical,

        high=high,

        medium=medium,

        low=low,

        info=info

    )