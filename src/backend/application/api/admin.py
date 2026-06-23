from datetime import datetime, timedelta
from http import HTTPStatus
from flask import Blueprint,jsonify, request
from flask_jwt_extended import current_user, jwt_required
from application.database import db
import calendar

from application.models import Book, Genre, OwnedBook, User, UserBookAccess
from application.exception_handler import CustomError


admin = Blueprint('admin', __name__)


# 1. Get total number of active users
@admin.route('/active_users_count', methods=['GET'])
def get_active_users_count():
    active_users_count = User.query.filter_by(is_active=True,role='User').count()
    return jsonify({'active_users_count': active_users_count})

# 2. Get total number of users who have active premium subscription
@admin.route('/active_premium_users_count', methods=['GET'])
def get_active_premium_users_count():
    active_premium_users_count = User.query.filter_by(is_active=True, premium_user=True).count()
    return jsonify({'active_premium_users_count': active_premium_users_count})



# 3. Sales data for last 12 months (Number of entries in OwnedBook per month)
@admin.route('/sales_data_last_12_months', methods=['GET'])
def get_sales_data_last_12_months():
    today = datetime.now()
    sales_data = []
    for i in range(12):
        start_date = today.replace(day=1) - timedelta(days=i*30)  # First day of the month
        end_day = calendar.monthrange(start_date.year, start_date.month)[1]  # Last day of the month
        end_date = start_date.replace(day=end_day)
        sales_count = OwnedBook.query.filter(OwnedBook.buy_date >= start_date, OwnedBook.buy_date <= end_date).count()
        sales_data.append({'month': start_date.strftime('%b'), 'sales_count': sales_count})
    return jsonify({'sales_data_last_12_months': sales_data})



# 4. Get data for number of entries added (access_started) in UserBookAccess per month
@admin.route('/user_book_access_data_last_12_months', methods=['GET'])
def get_user_book_access_data_last_12_months():
    today = datetime.now()
    # twelve_months_ago = today - timedelta(days=365)
    access_data = []
    for i in range(12):
        # start_date = twelve_months_ago.replace(day=1)  # First day of the month
        start_date = today.replace(day=1) - timedelta(days=i*30) 
        # end_date = twelve_months_ago.replace(day=1, month=today.month, year=today.year) - timedelta(days=1)  # Last day of the month
        end_day = calendar.monthrange(start_date.year, start_date.month)[1]
        end_date = start_date.replace(day=end_day)
        access_count = UserBookAccess.query.filter(UserBookAccess.access_started >= start_date, UserBookAccess.access_started <= end_date).count()
        access_data.append({'month': start_date.strftime('%b'), 'sales_count': access_count})
        # twelve_months_ago = twelve_months_ago.replace(day=1) - timedelta(days=1)  # Move to the previous month
    return jsonify({'user_book_access_data_last_12_months': access_data})

@admin.route('/revoke_access', methods=['PUT'])
def revoke_book_access():
    data = request.json
    user_id = data.get('user_id')
    book_id = data.get('book_id')

    existing_entry = UserBookAccess.query.filter_by(user_id=user_id, book_id=book_id).first()

    if not existing_entry:
        return jsonify(message="Given book or user does not exist"), 400
    
    existing_entry.access_expiration = datetime.now()
    db.session.commit()

    print(user_id,book_id)
    return jsonify(message="Access of book revoked successfully for the user"),200

@admin.route('/active_users', methods=['GET'])
@jwt_required()
def get_active_users():
    active_users = User.query.filter(User.role!='Admin').all()
    res = []
    for user in active_users:
        user_dict = user.as_dict()
        ab = len(user.access_books)
        ob = len(user.owned_books)
        user_dict['no_accessed_books'] = ab
        user_dict['no_owned_books'] = ob
        res.append(user_dict)
    return jsonify(res),200

@admin.route('/user/<user_id>', methods=['GET'])
@jwt_required()
def get_user_details_by_id(user_id):
    user = User.query.filter(User.id==user_id).first()
    user_dict = user.as_dict()
    ab = len(user.access_books)
    ob = len(user.owned_books)
    user_dict['no_accessed_books'] = ab
    user_dict['no_owned_books'] = ob
    
    return jsonify(user_dict),200

@admin.route('/active_premium_users', methods=['GET'])
@jwt_required()
def get_active_premium_users():
    if current_user.role=='Admin':
        premium_users = User.query.filter_by(is_active=True, premium_user=True, role='User').all()
        res = []
        for user in premium_users:
            res.append(user.as_dict())
        return jsonify({'premium_users': res}),200
    else:
        return jsonify({'message' : 'You do not have access to this resource'}), 403

@admin.route('/toggle_activation_status', methods=['PUT'])
@jwt_required()
def toggle_activation_status():
    
    data = request.json
    user_id = data.get('user_id')
    existing_entry = User.query.filter_by(id=user_id).first()

    if not existing_entry:
        return jsonify(message="Given user does not exist"), 400
    
    existing_entry.is_active = not existing_entry.is_active
    db.session.commit()
    msg = 'Activated' if existing_entry.is_active else 'Deactivated'
    return jsonify({"message":f"Account {msg} successfully for {existing_entry.first_name}"}),200


@admin.route('/user/accessed_books/<user_id>', methods=['GET'])
def get_user_access_books(user_id):
    try:
        my_books = UserBookAccess.query.filter(UserBookAccess.user_id==user_id).all()
        status = HTTPStatus.OK
        my_books_to_send = []
        for b in my_books:
            details = {
              "access_expiration": b.access_expiration,
                "access_started": b.access_started,
                "book_id": b.book_id,
                "id":b.id,
                "last_touched":b.last_touched,
                "user_id":b.user_id
            }
            details['book_name'] = str(db.session.query(Book.name).filter(Book.id == b.book_id).first()).strip("(),'.")
            my_books_to_send.append(details)
            
        return jsonify(my_books_to_send), status
    except Exception as e:
        raise CustomError(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            error_code="U-L-1",
            error_message=str(e),
        )

@admin.route('/user/owned_books/<user_id>', methods=['GET'])
def get_user_owned_books(user_id):
    try:
        my_books = OwnedBook.query.filter(OwnedBook.user_id==user_id).all()
        status = HTTPStatus.OK
        my_books_to_send = []
        for b in my_books:
            details = {
              "buy_date": b.buy_date,
                "payment_status": b.payment_status,
                "book_id": b.book_id,
                "id":b.id,
                "last_touched":b.last_touched,
                "user_id":b.user_id
            }
            details['book_name'] = str(db.session.query(Book.name).filter(Book.id == b.book_id).first()).strip("(),'.")
            my_books_to_send.append(details)
            
        return jsonify(my_books_to_send), status
    except Exception as e:
        raise CustomError(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            error_code="U-L-1",
            error_message=str(e),
        )
    
# ADMIN CRUD APIS FOR BOOKS AND GENRES
######################################
######################################
######################################
######################################
# ADMIN CRUD APIS FOR BOOKS AND GENRES

@admin.route('/genres', methods=['POST'])
@jwt_required()
def create_genre():
    if current_user.role=='Admin':
        pass
    else:
        return jsonify({'message': 'You do not have this access'}), 403
    data = request.json
    name = data.get('name')
    description = data.get('description')
    parent_genre_id = data.get('parent_genre_id')
    if not parent_genre_id:
        parent_genre_id = 0

    genre = Genre(name=name, description=description, parent_genre_id=parent_genre_id)
    db.session.add(genre)
    db.session.commit()

    return jsonify({'message': 'Genre created successfully', 'genre_id': genre.id}), 201


# Update genre API
@admin.route('/genres/<int:genre_id>', methods=['PUT'])
@jwt_required()
def update_genre(genre_id):
    genre = Genre.query.get_or_404(genre_id)
    data = request.json
    for key, value in data.items():
        if hasattr(genre, key):
            setattr(genre, key, value)
    db.session.commit()
    return jsonify({'message': 'Genre updated successfully'})

# Delete genre API
@admin.route('/genres/<int:genre_id>', methods=['DELETE'])
def delete_genre(genre_id):
    genre = Genre.query.get_or_404(genre_id)
    db.session.delete(genre)
    db.session.commit()
    return jsonify({'message': 'Genre deleted successfully'})
