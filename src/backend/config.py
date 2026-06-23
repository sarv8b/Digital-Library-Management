from datetime import timedelta
import os
current_dir = os.path.abspath(os.path.dirname(__file__))

class Config():
    DEBUG = False
    TESTING = False
    JWT_SECRET_KEY = ''

class LocalDevelopmentConfig(Config):
    SQLITE_DB_DIR = os.path.join(current_dir, "db_directory")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(SQLITE_DB_DIR, "dev-db.sqlite3")
    print(SQLALCHEMY_DATABASE_URI)
    DEBUG = True
    JWT_SECRET_KEY = '*@\-mischiefmanaged-/@*'
    JWT_TOKEN_LOCATION = ["headers"]
    # JWT_COOKIE_DOMAIN = 'http://localhost:5173'
    # JWT_COOKIE_SECURE = True
    # JWT_COOKIE_CSRF_PROTECT = True
    # JWT_CSRF_IN_COOKIES = False
    # JWT_SESSION_COOKIE = True
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)

# class ProductionConfig(Config):
#     SQLITE_DB_DIR = os.path.join(current_dir, "./db_directory")
#     SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(SQLITE_DB_DIR, "proddb1.sqlite3")
#     DEBUG = False
#     JWT_SECRET_KEY = ''''''
