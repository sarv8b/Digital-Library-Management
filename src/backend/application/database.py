from flask_sqlalchemy import SQLAlchemy
import redis

engine = None
db = SQLAlchemy()
redis_client = redis.StrictRedis(host='localhost', port=6379, db=0)