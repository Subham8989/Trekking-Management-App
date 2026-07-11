from sqlalchemy import Enum
from datetime import datetime, UTC
from uuid import uuid4

from ..extensions import db
from ..utils import UserRole
class User(db.Model):
  __tablename__ = "users"

  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid4()))
  name = db.Column(db.String(200), nullable=False)
  username = db.Column(db.String(100), nullable=False, unique=True)
  password = db.Column(db.String(255), nullable=False)
  email = db.Column(db.String(100), nullable=False, unique=True)
  role = db.Column(Enum(UserRole), nullable=False, default=UserRole.USER)
  created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC))
  updated_at = db.Column(db.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))