from sqlalchemy import Enum, ForeignKey
from datetime import datetime, UTC
from uuid import uuid4

from ..extensions import db
from ..utils import UserRole, TrekStatus, TrekDifficulty, StaffStatus, UserStatus, BookingStatus

class Trek(db.Model):
  __tablename__ = "treks"

  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid4()))
  name = db.Column(db.String(50), nullable=False)
  location = db.Column(db.String(70), nullable=False)
  difficulty = db.Column(Enum(TrekDifficulty), nullable=False, default=TrekDifficulty.MODERATE)
  duration = db.Column(db.Integer, nullable=False, default=0)
  slots = db.Column(db.Integer, nullable=False, default=0)
  status = db.Column(Enum(TrekStatus), nullable=False, default=TrekStatus.OPEN)

  staff_id = db.Column(db.String, ForeignKey("staffs.id"), nullable=False)
  staff = db.relationship("Staff", back_populates="treks")

  bookings = db.relationship("Booking", back_populates="trek", cascade="all, delete-orphan")

  created_at = db.Column(
    db.DateTime(timezone=True),
    nullable=False,
    default=lambda: datetime.now(UTC)
  )
  updated_at = db.Column(
    db.DateTime(timezone=True),
    nullable=False,
    default=lambda: datetime.now(UTC),
    onupdate=lambda: datetime.now(UTC)
  )

class User(db.Model):
  __tablename__ = "users"

  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid4()))
  name = db.Column(db.String(200), nullable=False)
  username = db.Column(db.String(100), nullable=False, unique=True)
  password = db.Column(db.String(255), nullable=False)
  email = db.Column(db.String(100), nullable=False, unique=True)
  role = db.Column(Enum(UserRole), nullable=False, default=UserRole.USER)

  staff = db.relationship(
    "Staff",
    back_populates="user",
    uselist=False,
    cascade="all, delete-orphan"
  )

  userstatus = db.relationship(
    "UserStatusModel",
    back_populates="user",
    uselist=False,
    cascade="all, delete-orphan"
  )

  bookings = db.relationship("Booking", back_populates="user", cascade="all, delete-orphan")

  created_at = db.Column(
    db.DateTime(timezone=True),
    nullable=False,
    default=lambda: datetime.now(UTC)
  )
  updated_at = db.Column(
    db.DateTime(timezone=True),
    nullable=False,
    default=lambda: datetime.now(UTC),
    onupdate=lambda: datetime.now(UTC)
  )


class Staff(db.Model):
  __tablename__ = "staffs"

  id = db.Column(db.String, db.ForeignKey("users.id"), primary_key=True)
  user = db.relationship("User", back_populates="staff")
  contact = db.Column(db.Integer, unique=True, nullable=False)
  experience = db.Column(db.Integer, default=0)
  status = db.Column(Enum(StaffStatus), default=StaffStatus.ACTIVE, nullable=False)
  treks = db.relationship("Trek", back_populates="staff")

class UserStatusModel(db.Model):
  __tablename__ = "userstatus"

  id = db.Column(db.String, db.ForeignKey("users.id"), primary_key=True)

  user = db.relationship(
    "User",
    back_populates="userstatus"
  )

  status = db.Column(
    Enum(UserStatus),
    default=UserStatus.ACTIVE,
    nullable=False
  )

class Booking(db.Model):
  __tablename__ = "bookings"

  id = db.Column(db.String, primary_key=True, default=lambda: str(uuid4()))
  status = db.Column(Enum(BookingStatus), default=BookingStatus.BOOKED, nullable=False)
  user_id = db.Column(db.String, db.ForeignKey("users.id"), nullable=False)
  trek_id = db.Column(db.String, db.ForeignKey("treks.id"), nullable=False)
  created_at = db.Column(db.DateTime, default=lambda: datetime.now(UTC))
  user = db.relationship("User", back_populates="bookings")
  trek = db.relationship("Trek", back_populates="bookings")