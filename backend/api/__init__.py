from flask import Flask
from .extensions import db, api, jwt, migrate, cors, cache, mail
# from .utils import check_admin_status
# from . import models

def create_app(config_class=None):
  app = Flask(__name__)

  app.config.from_object(config_class)

  from .routes import register_resources
  register_resources()
  
  mail.init_app(app)
  cache.init_app(app)
  cors.init_app(app)
  api.init_app(app)
  jwt.init_app(app)
  db.init_app(app)
  from . import models
  migrate.init_app(app, db, directory="api/migrations")

  # with app.app_context():
  #   check_admin_status()

  return app