from flask_restful import Resource
from flask import request
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from ..utils import UserRole
from ..models import User
from ..extensions import db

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