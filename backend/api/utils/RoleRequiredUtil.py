import functools
from flask_jwt_extended import jwt_required, get_jwt

from .UserRoleUtil import UserRole

def role_required(role: UserRole):
  def decorator(func):
    @functools.wraps(func)
    @jwt_required()
    def wrapper(*args, **kwargs):
      claims = get_jwt()
      if claims["role"] != role.value:
        return { "message": "You are not allowed to access this endpoint!", "flag": "danger" }, 403
      return func(*args, **kwargs)
    return wrapper
  return decorator