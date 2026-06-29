from scanner.report_generator import ReportGenerator
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_file,
    abort
)
from flask_login import login_required, current_user
import validators

from models import db
from models.scan import Scan
from models.vulnerability import Vulnerability

from scanner.crawler import WebCrawler
from scanner.headers import SecurityHeaders
from scanner.cookies import CookieAnalyzer
from scanner.forms import FormAnalyzer
from scanner.vulnerability_engine import VulnerabilityEngine

scan = Blueprint("scan", __name__)


# ==========================================================
# New Scan
# ==========================================================

@scan.route("/new_scan", methods=["GET", "POST"])
@login_required
def new_scan():

    if request.method == "POST":

        target_url = request.form["target_url"].strip()

        if not validators.url(target_url):

            flash("Please enter a valid URL.", "danger")
            return redirect(url_for("scan.new_scan"))

        # -----------------------------------------
        # Create Scan Record
        # -----------------------------------------

        new_scan = Scan(
            target_url=target_url,
            status="Pending",
            user_id=current_user.id
        )

        db.session.add(new_scan)
        db.session.commit()

        # -----------------------------------------
        # Website Crawler
        # -----------------------------------------

        crawler = WebCrawler(target_url)

        crawl_results = crawler.crawl()

        # -----------------------------------------
        # Security Headers
        # -----------------------------------------

        header_scanner = SecurityHeaders(target_url)

        header_results = header_scanner.analyze()

        # -----------------------------------------
        # Cookie Analysis
        # -----------------------------------------

        cookie_scanner = CookieAnalyzer(target_url)

        cookie_results = cookie_scanner.analyze()

        # -----------------------------------------
        # Form Analysis
        # -----------------------------------------

        form_scanner = FormAnalyzer(target_url)

        form_results = form_scanner.analyze()

        # -----------------------------------------
        # Vulnerability Detection
        # -----------------------------------------

        engine = VulnerabilityEngine()

        engine.analyze_headers(header_results)

        engine.analyze_cookies(cookie_results)

        engine.analyze_forms(form_results)

        findings = engine.get_findings()

        # -----------------------------------------
        # Save Vulnerabilities
        # -----------------------------------------

        for finding in findings:

            vulnerability = Vulnerability(

                vulnerability_type=finding["name"],

                severity=finding["severity"],

                description=finding["description"],

                evidence="Automatically detected during scan.",

                recommendation=finding["recommendation"],

                scan_id=new_scan.id

            )

            db.session.add(vulnerability)

        db.session.commit()

        # -----------------------------------------
        # Mark Scan Completed
        # -----------------------------------------

        new_scan.status = "Completed"

        db.session.commit()

        # -----------------------------------------
        # Terminal Output
        # -----------------------------------------

        print("\n========== CRAWLER REPORT ==========")

        print(f"Status Code : {crawl_results['status']}")

        print(f"Total Links : {len(crawl_results['links'])}")

        print(f"Total Forms : {crawl_results['forms']}")

        print("\nFirst 10 Links:\n")

        for link in crawl_results["links"][:10]:
            print(link)

        print("\n====================================")

        print("\n========== SECURITY HEADERS ==========\n")

        for result in header_results:
            print(result)

        print("\n======================================")

        print("\n========== COOKIE ANALYSIS ==========\n")

        for cookie in cookie_results:
            print(cookie)

        print("\n=====================================")

        print("\n========== FORM ANALYSIS ==========\n")

        if len(form_results) == 0:
            print("No forms detected.")
        else:
            for form in form_results:
                print(form)

        print("\n===================================")

        print("\n========== VULNERABILITIES ==========\n")

        if len(findings) == 0:
            print("No vulnerabilities detected.")
        else:
            for finding in findings:
                print(finding)

        print("\n=====================================")

        flash(
            "Scan Completed Successfully!",
            "success"
        )

        return redirect(
            url_for(
                "scan.scan_result",
                scan_id=new_scan.id
            )
        )

    return render_template("new_scan.html")


# ==========================================================
# Scan History
# ==========================================================

@scan.route("/history")
@login_required
def history():

    search = request.args.get("search", "").strip()

    status = request.args.get("status", "").strip()

    query = Scan.query.filter_by(
        user_id=current_user.id
    )

    # Search by Target URL
    if search:

        query = query.filter(
            Scan.target_url.ilike(f"%{search}%")
        )

    # Filter by Status
    if status:

        query = query.filter(
            Scan.status == status
        )

    scans = query.order_by(
        Scan.scan_date.desc()
    ).all()

    return render_template(

        "history.html",

        scans=scans,

        search=search,

        status=status

    )

# ==========================================================
# Delete Scan
# ==========================================================

@scan.route("/delete_scan/<int:id>")
@login_required
def delete_scan(id):

    scan_record = Scan.query.get_or_404(id)

    if scan_record.user_id != current_user.id:

        flash(
            "Unauthorized Action!",
            "danger"
        )

        return redirect(url_for("scan.history"))

    Vulnerability.query.filter_by(
        scan_id=id
    ).delete()

    db.session.delete(scan_record)

    db.session.commit()

    flash(
        "Scan Deleted Successfully!",
        "success"
    )

    return redirect(url_for("scan.history"))


# ==========================================================
# Scan Result Page
# ==========================================================

@scan.route("/scan_result/<int:scan_id>")
@login_required
def scan_result(scan_id):

    scan_record = Scan.query.get_or_404(scan_id)

    vulnerabilities = Vulnerability.query.filter_by(
        scan_id=scan_id
    ).all()

    generator = ReportGenerator()

    pdf_file = generator.generate(    
        scan_record,
        vulnerabilities
    )

    return render_template(
    "scan_result.html",
    scan=scan_record,
    vulnerabilities=vulnerabilities,
    pdf_file=pdf_file
)

# ==========================================================
# Reports
# ==========================================================

@scan.route("/reports")
@login_required
def reports():

    scans = Scan.query.filter_by(
        user_id=current_user.id,
        status="Completed"
    ).order_by(
        Scan.scan_date.desc()
    ).all()

    return render_template(
        "reports.html",
        scans=scans
    )

import os
from flask import send_file, abort

@scan.route("/download_report/<int:scan_id>")
@login_required
def download_report(scan_id):

    filename = os.path.join(
        "reports",
        f"scan_{scan_id}.pdf"
    )

    if not os.path.exists(filename):

        abort(
            404,
            description="PDF report not found."
        )

    return send_file(

        filename,

        as_attachment=True,

        download_name=f"scan_{scan_id}.pdf"

    )