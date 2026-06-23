from sqlalchemy import func
from application.database import db
from uuid import uuid4

class User(db.Model):
    id = db.Column(db.String(), primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    phone_no = db.Column(db.String(15))
    password = db.Column(db.Text(), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    role = db.Column(db.String(15), default='User')
    is_active = db.Column(db.Boolean, unique=False, default=True)
    premium_user = db.Column(db.Boolean, unique=False, default=False)
    premium_started = db.Column(db.DateTime)
    premium_expiration = db.Column(db.DateTime)
    owned_books = db.relationship('OwnedBook', backref='user', lazy=False)
    access_books = db.relationship('UserBookAccess', backref='user', lazy=False)
    rating_reviews = db.relationship('RatingReview', backref='user', lazy=True)

    def __init__(self, **kwargs):
        super(User, self).__init__(**kwargs)
        self.id = str(uuid4())  

    def as_dict(self):
       return {c.name: getattr(self, c.name) for c in self.__table__.columns}

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    image = db.Column(db.LargeBinary, nullable=True)
    file = db.Column(db.Text, nullable=True)
    language = db.Column(db.String(50), nullable=True)
    publication_date = db.Column(db.DateTime, nullable=True)
    price = db.Column(db.Float, nullable=True)
    rating_reviews = db.relationship('RatingReview', backref='book', lazy=True)
    average_rating = db.Column(db.Float, nullable=True)
    genres = db.relationship('Genre', secondary='book_genre', backref='books', lazy='dynamic')
    authors = db.relationship('Author',secondary='book_authors', backref='books',lazy='joined')

    def as_dict(self):
        # Exclude 'file' column using dictionary comprehension
        return {c.name: getattr(self, c.name) for c in self.__table__.columns if c.name != 'file'}
        
class Genre(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    parent_genre_id = db.Column(db.Integer, db.ForeignKey('genre.id'), nullable=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)

class BookGenre(db.Model):
    __tablename__ = 'book_genre'
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    genre_id = db.Column(db.Integer, db.ForeignKey('genre.id'), nullable=False)

class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    # books = db.relationship('Book', secondary='book_authors', lazy='dynamic')

class BookAuthors(db.Model):
    __tablename__ = 'book_authors'
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('author.id'), nullable=False)

class UserBookAccess(db.Model):
    __tablename__ = 'user_book_access'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    # has_access = db.Column(db.Boolean, nullable=False)
    access_started = db.Column(db.DateTime, nullable=True)
    access_expiration = db.Column(db.DateTime, nullable=True)
    last_touched = db.Column(db.DateTime, nullable=True) # update this when user clicks on read now
    def as_dict(self):
       return {c.name: getattr(self, c.name) for c in self.__table__.columns}

class OwnedBook(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, nullable=False)
    buy_date = db.Column(db.DateTime, nullable=False)
    payment_status = db.Column(db.String(50), nullable=False)
    last_touched = db.Column(db.DateTime, nullable=True) # update this when user clicks on read now
    def as_dict(self):
       return {c.name: getattr(self, c.name) for c in self.__table__.columns}

class RatingReview(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    review = db.Column(db.Text)
    created_on = db.Column(db.DateTime, server_default=func.now())
    modified_on = db.Column(db.DateTime, server_default=func.now(), onupdate=func.now())
 