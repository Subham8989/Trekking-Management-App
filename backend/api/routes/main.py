from flask_restful import Resource
from flask import request
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from ..utils import UserRole, TrekDifficulty, TrekStatus, StaffStatus, UserStatus, BookingStatus
from ..models import User, Staff, Trek, UserStatusModel, Booking
from ..extensions import db, cache
from sqlalchemy import func

class Register(Resource):
  def post(self):
    data = request.get_json()
    name = data.get("name")
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    hashed_password = generate_password_hash(password)

    user = User.query.filter_by(username=username).first()
    if user:
      return { "message": "User already exists!", "flag": "warning" }, 409
    
    user = User.query.filter_by(email=email).first()
    if user:
      return { "message": "Email already exists!", "flag": "warning" }, 409

    new_user = User(name=name, username=username, email=email, password=hashed_password, role=UserRole.USER)
    db.session.add(new_user)
    db.session.flush()
    new_user_status = UserStatusModel(id=new_user.id)
    db.session.add(new_user_status)
    db.session.commit()
    token = create_access_token(identity=new_user.username, additional_claims={ "role": UserRole.USER.value })
    return { "message": "Registration Successful!", "flag": "success", "token": token, "username": new_user.username }, 201
  
class Login(Resource):
  def post(self):
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()
    if not user:
      return { "message": "User does not exist!", "flag": "danger" }, 401
    
    if check_password_hash(user.password, password):
      token = create_access_token(identity=user.username, additional_claims={ "role": user.role.value })
      return { "message": "Login Successful!", "flag": "success", "token": token, "role": user.role.value, "username": user.username }, 200
    
    return { "message": "Wrong Password!", "flag": "danger" }, 401
  
class StaffRegistration(Resource):
  def post(self):
    data = request.get_json()
    name = data.get("name")
    username = data.get("username")
    password = data.get("password")
    email = data.get("email")
    contact = data.get("contact")
    experience = data.get("experience")

    staff = User.query.filter_by(username=username).first()
    if staff:
      return { "message": "Staff already exists!" }, 409
    
    staff = User.query.filter_by(email=email).first()
    if staff:
      return { "message": "Staff already exists!" }, 409
    
    user = User(name=name, username=username, email=email, password=generate_password_hash(password), role=UserRole.STAFF)
    db.session.add(user)
    db.session.flush()
    staff = Staff(id=user.id, contact=contact, experience=experience)
    db.session.add(staff)
    db.session.commit()
    token = create_access_token(identity=user.username, additional_claims={ "role": user.role.value })
    return { "message": "Registration Successful!", "flag": "success", "token": token, "username": user.username }, 201
  

class GetStaffs(Resource):
  def get(self):
    staffs = User.query.filter_by(role=UserRole.STAFF).all()
    res = []
    for staff in staffs:
      res.append({ "name": staff.name, "username": staff.username })

    return res, 200
  
class CreateTrek(Resource):
  def post(self):
    data = request.get_json()
    name = data.get("name")
    location = data.get("location")
    difficulty = data.get("difficulty")
    duration = data.get("duration")
    slots = data.get("slots")
    status = data.get("status")
    staff_username = data.get("staff_username")

    staff = User.query.filter_by(username=staff_username).first()
    staff_id = staff.id

    new_trek = Trek(name=name, location=location, difficulty=TrekDifficulty(difficulty), duration=duration, slots=slots, status=TrekStatus(status), staff_id=staff_id)
    db.session.add(new_trek)
    db.session.commit()

    return { "message": "New trek created!" , "flag": "success" }, 200
    
class GetTreks(Resource):
  def get(self):
    treks = Trek.query.all()
    res = []
    for trek in treks:
      res.append({
        "id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "duration": trek.duration,
        "slots": trek.slots,
        "status": trek.status.value,
        "staff_name": User.query.filter_by(id=trek.staff_id).first().name
      })

    return res, 200
  
class DeleteTreks(Resource):
  def delete(self, id):
    try:
      trek = Trek.query.get(id)
      if not trek:
        return { "message": "Trek not found!" }, 404
      db.session.delete(trek)
      db.session.commit()
      return { "message": "Deleted Successfully" }, 200
    except Exception as e:
      db.session.rollback()
      return { "message": f"Error Occured: {e}" }, 500

class GetStaffCredentials(Resource):
  def get(self):
    staffs = User.query.filter_by(role=UserRole.STAFF).all()
    res = []
    for staff in staffs:
      res.append({
        "id": staff.id,
        "name": staff.name,
        "username": staff.username,
        "email": staff.email,
        "contact": Staff.query.get(staff.id).contact,
        "experience": Staff.query.get(staff.id).experience,
        "status": Staff.query.get(staff.id).status.value,
        "treks": len(Staff.query.get(staff.id).treks)
      })

    return res, 200
  
class MakeStaffBlacklisted(Resource):
  def post(self):
    data = request.get_json()
    staff_id = data.get("id")
    staff = Staff.query.get(staff_id)
    if staff.status == StaffStatus.ACTIVE:
      staff.status = StaffStatus.BLOCKED

    db.session.commit()
    return { "message": "Staff Blacklisted" }, 200

class MakeStaffWhitelisted(Resource):
  def post(self):
    data = request.get_json()
    staff_id = data.get("id")
    staff = Staff.query.get(staff_id)
    if staff.status == StaffStatus.BLOCKED:
      staff.status = StaffStatus.ACTIVE

    db.session.commit()
    return { "message": "Staff Blacklisted" }, 200
  

class GetUserCredentials(Resource):
  def get(self):
    users = User.query.filter_by(role=UserRole.USER).all()
    res = []
    for user in users:
      res.append({ "id": user.id, "name": user.name, "username": user.username, "email": user.email, "status": user.userstatus.status.value, "treks": len(user.bookings) })

    return res, 200

class MakeUserBlacklisted(Resource):
  def post(self):
    data = request.get_json()
    user_id = data.get("id")
    user = UserStatusModel.query.get(user_id)
    if user.status == UserStatus.ACTIVE:
      user.status = UserStatus.BLOCKED

    db.session.commit()
    return { "message": "User Blacklisted" }, 200

class MakeUserWhitelisted(Resource):
  def post(self):
    data = request.get_json()
    user_id = data.get("id")
    user = UserStatusModel.query.get(user_id)
    if user.status == UserStatus.BLOCKED:
      user.status = UserStatus.ACTIVE

    db.session.commit()
    return { "message": "User Whitelisted" }, 200
  
class BookTrek(Resource):
  def post(self):
    data = request.get_json()
    username = data.get("username")
    trek_id = data.get("trek_id")

    user = User.query.filter_by(username=username).first()
    trek = Trek.query.get(trek_id)

    if trek.slots <= 0:
      return { "message": "No slots available" }, 400
    
    booking = Booking(user=user, trek=trek)
    trek.slots -= 1

    if trek.slots == 0:
      trek.status = TrekStatus.CLOSED

    db.session.add(booking)
    db.session.commit()

    return { "message": "Trek booked successfully!" }, 201
  
class GetTreksByUsername(Resource):
  def get(self, username: str):
    user = User.query.filter_by(username=username).first()
    bookings = Booking.query.filter_by(user_id=user.id).all()
    res = []
    for booking in bookings:
      res.append(booking.trek_id)

    return res, 200
  
class GetBookingsByUsername(Resource):
  def get(self, username: str):
    user = User.query.filter_by(username=username).first()
    bookings = Booking.query.filter_by(user_id=user.id).all()
    res = []
    for booking in bookings:
      trek = Trek.query.get(booking.trek_id)
      res.append({
        "booking_id": booking.id,
        "trek_id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "duration": trek.duration,
        "staff_name": User.query.get(trek.staff_id).name,
        "status": booking.status.value,
      })

    return res, 200

class CancelBooking(Resource):
  def post(self):
    data = request.get_json()
    booking_id = data.get("id")
    booking = Booking.query.get(booking_id)
    booking.status = BookingStatus.CANCELLED
    booking.trek.slots += 1 
    db.session.commit()

    return { "message": "Booking successfully canceled!" }, 200
  
class GetTreksByStaffUsername(Resource):
  def get(self, username: str):
    staff = User.query.filter_by(username=username).first()
    staff_treks = Trek.query.filter_by(staff_id=staff.id).all()
    res = []
    for trek in staff_treks:
      res.append({
        "trek_id": trek.id,
        "staff_id": staff.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "duration": trek.duration,
        "slots": trek.slots,
        "status": trek.status.value,
        "bookings": len(trek.bookings)
      })

    return res, 200
  
class StaffEditTrek(Resource):
  def put(self, id):
    data = request.get_json()

    trek = Trek.query.get(id)

    trek.name = data["name"]
    trek.duration = data["duration"]
    trek.slots = data["slots"]
    trek.status = TrekStatus(data["status"])

    db.session.commit()

    return {"message": "Trek updated successfully"}, 200
  

class CompleteTrek(Resource):
  def put(self, id):
    trek = Trek.query.get(id)

    trek.status = TrekStatus.CLOSED
    for booking in trek.bookings:
      if booking.status == BookingStatus.BOOKED:
        booking.status = BookingStatus.COMPLETED

    db.session.commit()

    return {
      "message": "Trek marked as completed successfully."
    }, 200
  

class GetUsersByTrek(Resource):
  def get(self, trek_id):
    trek = Trek.query.get(trek_id)

    data = []

    for booking in trek.bookings:
      data.append({
        "booking_id": booking.id,
        "name": booking.user.name,
        "username": booking.user.username,
        "email": booking.user.email,
        "status": booking.status.value,
        "booked_on": booking.created_at.strftime("%d-%m-%Y")
      })

    return data, 200
  

class AdminEditTrek(Resource):
  def put(self, id):
    data = request.get_json()

    trek = Trek.query.get_or_404(id)

    staff = User.query.filter_by(
        username=data["staff_username"]
    ).first()

    trek.name = data["name"]
    trek.location = data["location"]
    trek.difficulty = TrekDifficulty(data["difficulty"])
    trek.duration = int(data["duration"])
    trek.slots = int(data["slots"])
    trek.status = TrekStatus(data["status"])
    trek.staff_id = staff.id

    db.session.commit()

    return {
        "message": "Trek updated successfully"
    }, 200
  
class AdminDashboard(Resource):
  @cache.cached(timeout=60)
  def get(self):
    total_users = User.query.count()
    total_staff = Staff.query.count()
    total_treks = Trek.query.count()
    total_bookings = Booking.query.count()
    open_treks = Trek.query.filter(
      Trek.status == TrekStatus.OPEN
    ).count()
    closed_treks = Trek.query.filter(
      Trek.status == TrekStatus.CLOSED
    ).count()
    difficulty_data = (
    db.session.query(
      Trek.difficulty,
      func.count(Trek.id)
    )
      .group_by(Trek.difficulty)
      .all()
    )
    difficulty = {
      "easy": 0,
      "moderate": 0,
      "hard": 0
    }

    for diff, count in difficulty_data:
      difficulty[diff.value] = count    

    booking_status_data = (
      db.session.query(
        Booking.status,
        func.count(Booking.id)
      )
      .group_by(Booking.status)
      .all()
    )
    booking_status = {
      "booked":0,
      "completed":0,
      "cancelled":0
    }

    for status, count in booking_status_data:
      booking_status[status.value] = count

    trek_status = {
      "open": open_treks,
      "closed": closed_treks
    }

    monthly = (
      db.session.query(
        func.strftime("%m", Booking.created_at),
        func.count(Booking.id)
      )
      .group_by(func.strftime("%m", Booking.created_at))
      .all()
    )
    months = {
      "01":"Jan",
      "02":"Feb",
      "03":"Mar",
      "04":"Apr",
      "05":"May",
      "06":"Jun",
      "07":"Jul",
      "08":"Aug",
      "09":"Sep",
      "10":"Oct",
      "11":"Nov",
      "12":"Dec"
    }

    monthly_bookings = []

    for month, count in monthly:
      monthly_bookings.append({
        "month": months[month],
        "count": count
      })

    workload = (
      db.session.query(
        User.name,
        func.count(Trek.id)
      )
      .join(Staff, Staff.id == User.id)
      .outerjoin(Trek, Trek.staff_id == Staff.id)
      .group_by(User.name)
      .all()
    )

    staff_workload = []

    for name, treks in workload:
      staff_workload.append({
        "staff": name,
        "treks": treks
      })

    popular = (
      db.session.query(
        Trek.name,
        func.count(Booking.id)
      )
      .outerjoin(Booking)
      .group_by(Trek.name)
      .order_by(func.count(Booking.id).desc())
      .limit(10)
      .all()
    )
    popular_treks = []

    for trek, bookings in popular:
      popular_treks.append({
        "name": trek,
        "bookings": bookings
      })

    recent = (
      Booking.query
      .order_by(Booking.created_at.desc())
      .limit(10)
      .all()
    )

    recent_bookings = []
    for booking in recent:
      recent_bookings.append({
        "user": booking.user.name,
        "trek": booking.trek.name,
        "status": booking.status.value,
        "date": booking.created_at.strftime("%d %b %Y")
      })

    return {
      "cards":{
        "users":total_users,
        "staff":total_staff,
        "treks":total_treks,
        "bookings":total_bookings,
        "open":open_treks,
        "closed":closed_treks
      },
      "difficulty":difficulty,
      "booking_status":booking_status,
      "trek_status":trek_status,
      "monthly_bookings":monthly_bookings,
      "staff_workload":staff_workload,
      "popular_treks":popular_treks,
      "recent_bookings":recent_bookings
    },200
  
class StaffDashboard(Resource):
  def get(self):
    treks = Trek.query.all()
    assigned = len(treks)
    open_treks = len(
      [t for t in treks if t.status.value=="open"]
    )
    closed_treks = len(
      [t for t in treks if t.status.value=="closed"]
    )
    trek_list = []
    for trek in treks:
      trek_list.append({
        "id": trek.id,
        "name": trek.name,
        "difficulty": trek.difficulty.value,
        "duration": trek.duration,
        "slots": trek.slots,
        "status": trek.status.value
      })
    return {
      "cards":{
        "assigned":assigned,
        "open":open_treks,
        "closed":closed_treks
      },
      "treks":trek_list
    },200