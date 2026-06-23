from datetime import datetime, timedelta
from flask import Blueprint
from flask_jwt_extended import current_user, jwt_required
from application.database import db
from flask import Blueprint, jsonify, request

from application.models import OwnedBook, UserBookAccess


book_access = Blueprint('book_access', __name__)

@book_access.post('/add')
@jwt_required()
def add_user_book_access():
    # Get user_id and book_id from request data
    data = request.json
    user_id = data.get('user_id')
    book_id = data.get('book_id')
    

    # Remove expired or empty access entries for the user
    expired_entries = UserBookAccess.query.filter((UserBookAccess.user_id == user_id) & ((UserBookAccess.access_expiration < datetime.now()) | (UserBookAccess.access_expiration == None))).all()
    for entry in expired_entries:
        db.session.delete(entry)
    db.session.commit()

    # Check if there's an existing entry with the given user_id and book_id
    existing_entry = UserBookAccess.query.filter_by(user_id=user_id, book_id=book_id).first()

    if existing_entry:
        return jsonify(message="You already have access to this book."), 400

    # Check if the number of book_ids corresponding to the given user_id is already 5
    book_count = UserBookAccess.query.filter_by(user_id=user_id).count()

    if not current_user.premium_user and book_count >= 5:
        return jsonify(message="You already have access to 5 books. Upgrade to premium for more."), 400

    access_started = datetime.now()
    access_expiration = datetime.now() + timedelta(days=7)
    
    # Create a new entry for UserBookAccess
    new_entry = UserBookAccess(user_id=user_id, book_id=book_id, access_started=access_started, access_expiration=access_expiration)
    db.session.add(new_entry)
    db.session.commit()
    
    message = """ Book successfully added.
                  You can access the book in your library under 'My Books'.
                  """
    return jsonify(message=message), 200


@book_access.post('/buy')
@jwt_required()
def buy_owned_book():
    # Get user_id and book_id from request data
    data = request.json
    user_id = data.get('user_id')
    book_id = data.get('book_id')

    # Check if there's an existing entry with the given user_id and book_id
    existing_entry = OwnedBook.query.filter_by(user_id=user_id, book_id=book_id).first()

    if existing_entry:
        return jsonify(message="You already have access to this book."), 400

    
    # Create a new entry for UserBookAccess
    new_entry = OwnedBook(user_id=user_id, book_id=book_id, buy_date = datetime.now(), payment_status = 'Paid')
    db.session.add(new_entry)
    db.session.commit()
    
    message = """ Book successfully added. You can access the book in your library under 'My Purchases'.
                  """
    return jsonify(message=message), 200