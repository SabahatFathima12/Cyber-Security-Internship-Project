import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:

    SECRET_KEY = "Change_This_To_A_Strong_Random_Key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "database", "scanner.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    REPORT_FOLDER = "reports"

    LOG_FOLDER = "logs"