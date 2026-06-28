from flask import Flask

from config import Config

from models import db

# Import Models
from models.user import User
from models.scan import Scan
from models.vulnerability import Vulnerability

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


@app.route("/")
def home():

    return """
    <h1>Smart Web Application Vulnerability Scanner</h1>

    <h3>Phase 2 Completed Successfully</h3>

    <p>Database Connected Successfully</p>
    """

with app.app_context():
    db.create_all()
    print("✅ Database initialized successfully!")


if __name__ == "__main__":

    app.run(debug=True)