from flask import Flask
from config import Config

app = Flask(__name__)

app.config.from_object(Config)


@app.route("/")
def home():

    return """
    <h1>Smart Web Application Vulnerability Scanner</h1>
    <h3>Phase 1 Completed Successfully</h3>
    """


if __name__ == "__main__":

    app.run(debug=True)