from datetime import datetime, timedelta
from http import HTTPStatus
import json

from flask_jwt_extended import jwt_required
from application.database import db, redis_client
from application.exception_handler import CustomError
from flask import Blueprint, jsonify, request
from flask_restful import marshal_with, fields
from sqlalchemy.orm import joinedload, defer

from application.models import Author, Book, BookAuthors, OwnedBook, User, UserBookAccess
from ..tasks import update_last_touched

user_library = Blueprint('user_library', __name__)


book_output_fields = {
        "id": fields.Integer,
        "name": fields.String,
        "description": fields.String,
        "image": fields.Raw,
        "file": fields.String,
        "language": fields.String,
        "publication_date": fields.String,
        "price": fields.Float,
        "average_rating": fields.Float,
        "last_touched" : fields.String,
        "authors": fields.List(fields.String)
}

from application.database import db
from sqlalchemy import or_, func,text

# SAVE DATA OF THIS QUERY IN REDIS CACHE SO THAT WE DONT NEED TO CALL THIS FREQUENTLY
def get_last_6_books_from_redis(user_id):
    try:
        if redis_client.ping():
            key = f"user:{user_id}:last_6_books"
            cached_data = redis_client.get(key)
            if cached_data:
                return json.loads(cached_data.decode('utf-8'))
            else:
                return None
    except:
        return None



@user_library.route('/now_reading/<user_id>')
@marshal_with(book_output_fields)
def last_6_touched_books(user_id):

    cached_books = get_last_6_books_from_redis(user_id)
    if cached_books:
        print('cached, yes')
        print(len(cached_books),'done')
        return cached_books, 200

     # Fetch last 6 touched books from UserBookAccess and OwnedBook combined
    combined_query = (
        db.session.query(UserBookAccess.book_id.label('book_id'), UserBookAccess.last_touched.label('last_touched'))
        .filter(UserBookAccess.user_id == user_id)
        .union(
            db.session.query(OwnedBook.book_id.label('book_id'), OwnedBook.last_touched.label('last_touched'))
            .filter(OwnedBook.user_id == user_id)
        )
        .order_by(text('last_touched DESC'))  # Use text() function to specify order
        .limit(6)
        .subquery()
    )

    # Fetch book details based on combined query results
    # books = (
    #     db.session.query
    #     (Book.id,Book.name,Book.description,Book.image,Book.file,
    #      Book.language,Book.publication_date,Book.price,Book.average_rating,
    #      combined_query.c.last_touched)
    #     .join(combined_query, Book.id == combined_query.c.book_id)
    #     .order_by(combined_query.c.last_touched.desc())
    #     .all()
    # )
    books = (
        db.session.query
        (Book.id,Book.name,Book.description,Book.image,Book.file,
         Book.language,Book.publication_date,Book.price,Book.average_rating,
         combined_query.c.last_touched)
        #  .options(joinedload(Book.authors))  # Eagerly load BookAuthors
        #  .options(defer(Book.authors))
        #  .add_column(combined_query.c.last_touched.label("last_touched"))
        .join(combined_query, Book.id == combined_query.c.book_id)
        .order_by(combined_query.c.last_touched.desc())
        .all()
    )
    my_books = []
    for book in books:
        book_authors = db.session.query(Author).join(BookAuthors, BookAuthors.author_id == Author.id).filter(BookAuthors.book_id == book.id).all()
        author_names = [author.name for author in book_authors]
        my_books.append({
            "id": book.id,
            "name": book.name,
            "description": book.description,
            "image": book.image,
            "language": book.language,
            "file" : book.file,
            "publication_date": book.publication_date.strftime('%Y-%m-%d %H:%M:%S'),
            "price": book.price,
            "average_rating": book.average_rating,
            "authors": author_names,
            "last_touched" : book.last_touched.strftime('%Y-%m-%d %H:%M:%S') if book.last_touched else None  
        })

    key = f"user:{user_id}:last_6_books"
    print(len(my_books),'MY')
    try:
        if redis_client.ping():
            redis_client.set(key, json.dumps(my_books))
        
            redis_client.expire(key, 43200)  # Expires in 12 hour
    except:
        pass
    return my_books,200

def get_book_from_redis(user_id, book_id):
    try:
        if redis_client.ping():
            key = f"user:{user_id}:last_6_books"
            book_to_send = None
            cached_data = redis_client.get(key)
            if cached_data:
                books = json.loads(cached_data.decode('utf-8'))
                print(len(books),'This many cached')
                # print(book_id)
                # print(books[0]['id'],books[1]['id'])
                
                index=0
                for book in books:
                    index=index+1
                    # print(int(book['id']) == int(book_id))
                    if str(book['id']) == str(book_id):
                        book_to_send=book
                        print(len(books),'Sending')
                        return book_to_send,books,index
                
                return None,books,None
            else:
                return None,books,None
    except:
        return None,books,None
        
        
    

@user_library.route('/book/read')
def get_book_details():
    user_id = request.args.get('user_id')
    book_id = request.args.get('book_id')
    # Store fetched book data in Redis cache
    key = f"user:{user_id}:last_6_books"
    if not(user_id and book_id):
        return jsonify({'message': 'Missing parameters book_id or user_id'}), 422
    
    # Attempt to fetch data from Redis cache
    cached_book,books,index = get_book_from_redis(user_id, book_id)
    
    if cached_book:
        cached_book['last_touched'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        #USE CELERY FOR THIS
        # ub_obj = UserBookAccess.query.filter(UserBookAccess.book_id == book_id,UserBookAccess.user_id==user_id).first()
    
        # print('ub_obj',ub_obj)
        # if ub_obj:
        #     ub_obj.last_touched = datetime.now()
        # else:
        #     uo_obj = OwnedBook.query.filter(OwnedBook.book_id == book_id,OwnedBook.user_id==user_id).first()
        #     uo_obj.last_touched = datetime.now()
        # db.session.commit()
        update_last_touched.delay(user_id,book_id)
        #USE CELERY FOR THIS
        
        if len(books) < 6:
            print('LEN < 6',len(books))
            books.remove(cached_book)
            books.insert(0, cached_book)
        else:
            # Remove oldest book and add new book
            books.pop()  # Remove the last book
            books.remove(cached_book)
            books.insert(0, cached_book)

        # books[index]['last_touched'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        if redis_client.ping():
            redis_client.set(key, json.dumps(books))
        print('book was cached and updated')
        return jsonify(cached_book), 200

    # If data is not found in Redis cache, fetch it from the database
    book = Book.query.get(book_id)
    if not book:
        return jsonify({'message': 'Book not found'}), 404
    
    #USE CELERY FOR THIS
    # ub_obj = UserBookAccess.query.filter(UserBookAccess.book_id == book_id,UserBookAccess.user_id==user_id).first()
    
    # print('ub_obj',ub_obj)
    # if ub_obj:
    #     ub_obj.last_touched = datetime.now()
    # else:
    #     uo_obj = OwnedBook.query.filter(OwnedBook.book_id == book_id,OwnedBook.user_id==user_id).first()
    #     uo_obj.last_touched = datetime.now()
    # db.session.commit()
    update_last_touched.delay(user_id,book_id)
    #USE CELERY FOR THIS
    
    author_names = [author.name for author in book.authors]
    # Convert book object to dictionary
    book_data = {
        "id": book.id,
        "name": book.name,
        "description": book.description,
        "image": book.image,
        "language": book.language,
        "file": book.file,
        "publication_date": book.publication_date.strftime('%Y-%m-%d %H:%M:%S'),
        "price": book.price,
        "average_rating": book.average_rating,
        "authors":author_names,
        "last_touched" : datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # Add other fields as needed
    }

    
    # cached_data = redis_client.get(key)
    try:
        if books:
            # books = json.loads(cached_data.decode('utf-8'))
            if len(books) < 6:
                print('LEN < 6',len(books))
                books.insert(0, book_data)
            else:
                # Remove oldest book and add new book
                books.pop()  # Remove the last book
                books.insert(0, book_data)
            redis_client.set(key, json.dumps(books))
        else:
            # Initialize cache if it doesn't exist
            redis_client.set(key, json.dumps([book_data]))
    except:
        pass
    
    return jsonify(book_data), 200


@user_library.route('/my_books')
def get_my_books():
    user_id = request.args.get('user_id')
    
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

@user_library.route('/my_purchases')
def get_my_purchases():
    user_id = request.args.get('user_id')
    
    try:
        my_books = OwnedBook.query.filter(OwnedBook.user_id==user_id).all()
        status = HTTPStatus.OK
        # print(my_books[0].book_id)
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

@user_library.route('/user/get_premium/<user_id>', methods=['PUT'])
@jwt_required()
def get_premium(user_id):
    user = User.query.get_or_404(user_id)

    if not user:
        return jsonify({'message': 'User not found'}), 404
    if user.premium_user:
        return jsonify({'message': 'You are already a premium user'}), 400
    
    user.premium_user = True
    user.premium_started = datetime.now()
    user.premium_expiration = datetime.now() + timedelta(days=365)
    db.session.commit()
    return jsonify({'message': 'Upgraded to Premium!'}), 200

@user_library.route('/user/<user_id>', methods=['GET'])
@jwt_required()
def get_user_details_by_id(user_id):
    user = User.query.filter(User.id==user_id).first()
    user_dict = user.as_dict()
    
    return jsonify(user_dict),200
