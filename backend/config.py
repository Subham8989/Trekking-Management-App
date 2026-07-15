import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" +
        os.path.join(BASE_DIR, "api", "database", "database.db")
    )
    SECRET_KEY=os.getenv("SECRET_KEY")
    JWT_SECRET_KEY=os.getenv("JWT_SECRET_KEY")
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = "24f1000429@ds.study.iitm.ac.in"
    MAIL_PASSWORD = os.getenv("APP_KEY")
    MAIL_DEFAULT_SENDER = "24f1000429@ds.study.iitm.ac.in"

    CELERY_BROKER_URL = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND = "redis://localhost:6379/0"