from main import app
from application.models import *
from application.database import db 
from werkzeug.security import generate_password_hash
with app.app_context():
    db.create_all()
    
    new_user = User(
        email='user@example.com',
        phone_no='1234567890',
        first_name='John',
        last_name='Doe',
        role = 'Admin',
        password = generate_password_hash('random@Strring')
    )
    

    # Add the new user to the session and commit to the database
    db.session.add(new_user)
    db.session.commit()

    # users = User.query.filter_by(email='user2@example.com').all()
    # our_user = users[0]
    # our_user.email = 'user3@example.com'
    # db.session.commit()