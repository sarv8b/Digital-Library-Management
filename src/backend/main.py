import os
from dotenv import load_dotenv
load_dotenv()

from application.worker import celery_init_app
from celery.schedules import crontab
from application.tasks import daily_reminder
from config import LocalDevelopmentConfig
from flask import Flask
from application.database import db
from application.auth import jwt
from application.api.api_resources import api
from flask_cors import CORS
from application.auth import auth
from application.api.genres import genres
from application.api.books import books
from application.api.user_library import user_library
from application.api.book_access import book_access
from application.api.admin import admin


app = None
def create_app():
    app = Flask(__name__, template_folder="templates")

    CORS(app, origins=["http://127.0.0.1:5173","http://localhost:5173"],supports_credentials=True)
    # CORS(app, origins=["*"])

    if os.getenv('ENV', "development") == "production":
        raise Exception("No production config set up")
    else:
        print("... Starting Local Development ...")
        app.config.from_object(LocalDevelopmentConfig)
    
    
    db.init_app(app)
    api.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth, url_prefix = '/auth')
    app.register_blueprint(genres, url_prefix = '/genres')
    app.register_blueprint(books, url_prefix = '/books')
    app.register_blueprint(user_library, url_prefix = '/user_library')
    app.register_blueprint(book_access, url_prefix = '/book_access')
    app.register_blueprint(admin, url_prefix = '/admin')
    
    app.app_context().push()
    

    return app


app = create_app()
celery_app = celery_init_app(app)

@celery_app.on_after_configure.connect
def send_reminder(sender, **kwargs):
    sender.add_periodic_task(
        crontab(hour=14, minute=44, day_of_week=2),
        daily_reminder.s(),
    )


with app.app_context():
    import application.api.api


    




    
    


if __name__ == "__main__":
    app.run(
        # ssl_context=("cert.pem", "key.pem"),
        host="0.0.0.0",
        port="5000"
    )
    