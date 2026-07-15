from .main import Register, Login, StaffRegistration, GetStaffs, CreateTrek, GetTreks, DeleteTreks, GetStaffCredentials, MakeStaffBlacklisted, MakeStaffWhitelisted, GetUserCredentials, MakeUserBlacklisted, MakeUserWhitelisted, BookTrek, GetTreksByUsername, GetBookingsByUsername, CancelBooking
from ..extensions import api

def register_resources():
  api.add_resource(Register, "/register")
  api.add_resource(Login, "/login")
  api.add_resource(StaffRegistration, "/staff-registration")
  api.add_resource(GetStaffs, "/get-staffs")
  api.add_resource(CreateTrek, "/create-trek")
  api.add_resource(GetTreks, "/get-treks")
  api.add_resource(DeleteTreks, "/delete-treks/<string:id>")
  api.add_resource(GetStaffCredentials, "/get-staff-credentials")
  api.add_resource(MakeStaffBlacklisted, "/make-staff-blacklisted")
  api.add_resource(MakeStaffWhitelisted, "/make-staff-whitelisted")
  api.add_resource(GetUserCredentials, "/get-user-credentials")
  api.add_resource(MakeUserBlacklisted, "/make-user-blacklisted")
  api.add_resource(MakeUserWhitelisted, "/make-user-whitelisted")
  api.add_resource(BookTrek, "/book-trek")
  api.add_resource(GetTreksByUsername, "/get-treks-by-username/<string:username>")
  api.add_resource(GetBookingsByUsername, "/get-bookings-by-username/<string:username>")
  api.add_resource(CancelBooking, "/cancel-booking")