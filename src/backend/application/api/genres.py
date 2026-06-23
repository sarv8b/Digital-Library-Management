from http import HTTPStatus

from flask_cors import CORS
from application.database import db
from application.exception_handler import CustomError
from flask import Blueprint, request
from application.models import Book, BookGenre, Genre, OwnedBook, UserBookAccess
from sqlalchemy import func
from flask_restful import marshal_with, fields

genres = Blueprint('genres', __name__)
# CORS(genres)

genre_output_fields = {
    "id": fields.Integer,
    "parent_genre_id": fields.Integer,
    "name": fields.String,
    "description": fields.String,
}


@genres.get('/')
@marshal_with(genre_output_fields)
def get_all_genres():
    sort_by_popularity = request.args.get('sort_by_popularity')

    if sort_by_popularity == "true":
        
        # Get genre counts from UserBookAccess
        user_book_access_genre_counts = (
            db.session.query(
            Genre.id,
            Genre.name,
            Genre.description,
            Genre.parent_genre_id,
            func.count(Genre.id).label('count')
            )
            .join(BookGenre, BookGenre.genre_id == Genre.id)
            .join(Book, BookGenre.book_id == Book.id)
            .join(UserBookAccess, UserBookAccess.book_id == Book.id)
            .group_by(Genre.id).order_by(func.count(Genre.id).desc())
        )
        try:
            return user_book_access_genre_counts.all(), HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="G-R-1",
                # error_message="Something went wrong whiles fetching genres"
                error_message=str(e)
            )
    else:
        # Fallback to returning all genres without sorting
        try:
            genres = Genre.query.all()
            status = HTTPStatus.OK
            return genres, status
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="G-R-1",
                error_message="Something went wrong whiles fetching genres",
            )

@genres.get('/<int:genre_id>')
@marshal_with(genre_output_fields)
def get_genre_by_id(genre_id):
    try:
        genre = Genre.query.get(genre_id)
        if not genre:
            return {'message': 'Genre not found'}, HTTPStatus.NOT_FOUND
        return genre, HTTPStatus.OK
    except Exception as e:
        raise CustomError(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            error_code="G-1",
            error_message="Something went wrong while fetching genre by ID",
        ) 