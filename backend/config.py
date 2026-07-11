import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
  SQLALCHEMY_DATABASE_URI = (
      "sqlite:///" +
      os.path.join(BASE_DIR, "api", "database", "database.db")
  )
  SECRET_KEY=os.getenv("SECRET_KEY")
  JWT_SECRET_KEY=os.getenv("JWT_SECRET_KEY")