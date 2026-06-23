from datetime import datetime, timedelta
from flask import current_app as app, jsonify, request
from flask_jwt_extended import current_user, jwt_required
from application.database import db
from application.models import User
from celery import current_app as celery_app

@app.route('/')
def home():
    # print(celery_app.conf)

    # u = User.query.filter(User.id==current_user.id).first()
    # print(u)
    # return jsonify({"user" : current_user.as_dict()})
    ERROR_KEY = "ERROR"
    try:
        # from celery.task.control import inspect
        insp = celery_app.control.inspect()
        d = insp.stats()
        if not d:
            d = { ERROR_KEY: 'No running Celery workers were found.' }
    except IOError as e:
        from errno import errorcode
        msg = "Error connecting to the backend: " + str(e)
        if len(e.args) > 0 and errorcode.get(e.args[0]) == 'ECONNREFUSED':
            msg += ' Check that the RabbitMQ server is running.'
        d = { ERROR_KEY: msg }
    except ImportError as e:
        d = { ERROR_KEY: str(e)}
    
    
    return jsonify(d)
    # return jsonify(str(current_user.access_books))



