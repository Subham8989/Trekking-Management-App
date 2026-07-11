from ..extensions import db
from ..models import User
from ..utils import UserRole
from werkzeug.security import generate_password_hash
def check_admin_status():
  admin = User.query.filter_by(username="admin").first()

  if not admin:
    password = generate_password_hash("admin")
    admin = User(name="admin", username="admin", password=password, email="24f1000429@ds.study.iitm.ac.in", role=UserRole.ADMIN)
    db.session.add(admin)
    db.session.commit()