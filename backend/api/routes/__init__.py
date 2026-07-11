from .main import Register, Login, StaffRegistration, GetStaffs, CreateTrek
from ..extensions import api

def register_resources():
  api.add_resource(Register, "/register")
  api.add_resource(Login, "/login")
  api.add_resource(StaffRegistration, "/staff-registration")
  api.add_resource(GetStaffs, "/get-staffs")
  api.add_resource(CreateTrek, "/create-trek")