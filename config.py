import os

class Config:

    SECRET_KEY = "Change_This_To_A_Long_Random_Key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///database/scanner.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    REPORT_FOLDER = "reports"

    LOG_FOLDER = "logs"