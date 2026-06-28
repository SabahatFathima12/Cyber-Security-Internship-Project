from datetime import datetime

from models import db


class Scan(db.Model):

    __tablename__ = "scans"

    id = db.Column(db.Integer, primary_key=True)

    target_url = db.Column(db.String(500), nullable=False)

    status = db.Column(db.String(50), default="Pending")

    scan_date = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    vulnerabilities = db.relationship(
        "Vulnerability",
        backref="scan",
        lazy=True
    )

    def __repr__(self):

        return f"<Scan {self.target_url}>"