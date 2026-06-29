from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import os


class ReportGenerator:

    def generate(self, scan, vulnerabilities):

        filename = f"reports/scan_{scan.id}.pdf"

        doc = SimpleDocTemplate(filename)

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph("<b>Smart Web Vulnerability Scanner</b>", styles["Title"])
        )

        elements.append(
            Paragraph(f"<b>Target URL:</b> {scan.target_url}", styles["Normal"])
        )

        elements.append(
            Paragraph(f"<b>Status:</b> {scan.status}", styles["Normal"])
        )

        elements.append(
            Paragraph(f"<b>Scan ID:</b> {scan.id}", styles["Normal"])
        )

        elements.append(
            Paragraph("<br/>", styles["Normal"])
        )

        data = [

            [

                "Severity",

                "Vulnerability",

                "Recommendation"

            ]

        ]

        for vuln in vulnerabilities:

            data.append([

                vuln.severity,

                vuln.vulnerability_type,

                vuln.recommendation

            ])

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),

                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

                ("GRID", (0, 0), (-1, -1), 1, colors.black),

                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

                ("BOTTOMPADDING", (0, 0), (-1, 0), 10)

            ])

        )

        elements.append(table)

        doc.build(elements)

        return filename