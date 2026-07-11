from .main import Register, Login
from ..extensions import api

def register_resources():
  api.add_resource(Register, "/register")
  api.add_resource(Login, "/login")