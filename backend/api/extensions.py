from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_restful import Api
from flask_caching import Cache
from flask_mail import Mail

db = SQLAlchemy()
cors = CORS()
migrate = Migrate()
jwt = JWTManager()
api = Api()
cache =  Cache(config={ "CACHE_TYPE": "RedisCache", "CACHE_REDIS_URL": "redis://localhost:6379/0" })
mail = Mail()