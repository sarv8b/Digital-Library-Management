from datetime import datetime
from http import HTTPStatus

from flask_cors import CORS
from application.database import db
from application.exception_handler import CustomError
from flask import Blueprint, jsonify, request
from application.models import Author, Book, BookAuthors, BookGenre, Genre, OwnedBook, User, UserBookAccess
from sqlalchemy import func, or_
from sqlalchemy.orm import defer

from flask_restful import marshal_with, fields

books = Blueprint('books', __name__)
# CORS(books)

# book_output_fields = {
#     "total" : fields.Integer
# }
# book_output_fields["book"] = {}
# book_output_fields["book"]["id"] = fields.Integer
# book_output_fields["book"]["name"] = fields.String
# book_output_fields["book"]["description"] = fields.String
# book_output_fields["book"]["image"] = fields.Raw
# book_output_fields["book"]["file"] = fields.Raw
# book_output_fields["book"]["language"] = fields.String
# book_output_fields["book"]["publication_date"] = fields.DateTime
# book_output_fields["book"]["price"] = fields.Float
# book_output_fields["book"]["average_rating"] = fields.Float

book_output_fields = {
    "total": fields.Integer,
    "books": fields.List(fields.Nested({
        "id": fields.Integer,
        "name": fields.String,
        "description": fields.String,
        "image": fields.Raw,
        "language": fields.String,
        "publication_date": fields.DateTime,
        "price": fields.Float,
        "average_rating": fields.Float,
        "authors": fields.List(fields.String)
        
    }))
}

# book_output_fields = {
#     "id": fields.Integer,
#     "name": fields.String,
#     "description": fields.String,
#     "image": fields.Raw,
#     "file": fields.Raw,
#     "language": fields.String,
#     "publication_date": fields.DateTime,
#     "price": fields.Float,
#     "average_rating": fields.Float
#     }

@books.get('/trending')
@marshal_with(book_output_fields)
def get_trending_books():
    top = request.args.get('top')  
    page = request.args.get('page', 1, type=int)  
    per_page = request.args.get('per_page', 10, type=int) 

    if top:  
        try:
            top_books = (
                db.session.query(Book).options(defer(Book.file))
                .join(UserBookAccess, UserBookAccess.book_id == Book.id)
                .group_by(Book.id)
                .order_by(func.count(UserBookAccess.id).desc())
                .limit(6)
                .all()
            )
            trending_books = []
            for book in top_books:
                author_names = [author.name for author in book.authors]
                trending_books.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names  # Include author names as strings
                })
            return {"books": trending_books, "total": 6}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="TB-1",
                error_message="Something went wrong while fetching trending books",
            )
    else:  # Use pagination for all books
        try:
            paginated_books = (
                db.session.query(Book).options(defer(Book.file)) #this will improve performance of the query
                .join(UserBookAccess, UserBookAccess.book_id == Book.id)
                .group_by(Book.id)
                .order_by(func.count(UserBookAccess.id).desc())
                .paginate(page=page, per_page=per_page, error_out=False)
            )
            paginated_books_items = []
            for book in paginated_books.items:
                author_names = [author.name for author in book.authors]
                paginated_books_items.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names 
                })
            return {"books": paginated_books_items, "total": paginated_books.total}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="TB-2",
                error_message=str(e),
                            )

@books.get('/bestsellers')
@marshal_with(book_output_fields)
def get_best_selling_books():
    top = request.args.get('top')  
    page = request.args.get('page', 1, type=int)  
    per_page = request.args.get('per_page', 10, type=int) 

    if top:  
        try:
            top_books = (
                db.session.query(Book).options(defer(Book.file))
                .join(OwnedBook, OwnedBook.book_id == Book.id)
                .group_by(Book.id)
                .order_by(func.count(OwnedBook.id).desc())
                .limit(6)
                .all()
            )
            bestsellers = []
            for book in top_books:
                author_names = [author.name for author in book.authors]
                bestsellers.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names  # Include author names as strings
                })
            return {"books": bestsellers, "total": 6}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="BS-1",
                error_message="Something went wrong while fetching best seller books",
            )
    else:  # Use pagination for all books
        try:
            paginated_books = (
                db.session.query(Book).options(defer(Book.file))
                .join(OwnedBook, OwnedBook.book_id == Book.id)
                .group_by(Book.id)
                .order_by(func.count(OwnedBook.id).desc())
                .paginate(page=page, per_page=per_page, error_out=False)
            )
            paginated_books_items = []
            for book in paginated_books.items:
                author_names = [author.name for author in book.authors]
                paginated_books_items.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names 
                })
            return {"books": paginated_books_items, "total": paginated_books.total}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="BS-2",
                error_message=str(e),
            )

@books.get('/new_releases')
@marshal_with(book_output_fields)
def get_new_release_books():
    top = request.args.get('top')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    if top:
        try:
            top_books = (
                db.session.query(
                    Book
                ).options(defer(Book.file))
                .group_by(Book.id)
                .order_by(Book.publication_date.desc())
                .limit(6)
                .all()
            )
            new_releasess = []
            for book in top_books:
                author_names = [author.name for author in book.authors]
                new_releasess.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names  # Include author names as strings
                })
            return {"books": new_releasess, "total": 6}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="NR-1",
                error_message="Something went wrong while fetching new release books",
            )
    else:  # Use pagination for all books
        try:
            paginated_books = (
                db.session.query(
                    Book
                ).options(defer(Book.file))
                .group_by(Book.id)
                .order_by(Book.publication_date.desc())
                .paginate(page=page, per_page=per_page, error_out=False)
            )
            paginated_books_items = []
            for book in paginated_books.items:
                author_names = [author.name for author in book.authors]
                paginated_books_items.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names 
                })
            return {"books": paginated_books_items, "total": paginated_books.total}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="NR-2",
                error_message="Something went wrong while fetching new release books",
            )
        
@books.get('/top_rated')
@marshal_with(book_output_fields)
def get_highest_rated_books():
    top = request.args.get('top')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    if top:
        try:
            top_books = Book.query.options(defer(Book.file)).filter(Book.average_rating.isnot(None)).order_by(Book.average_rating.desc()).limit(6).all()  # Filter for non-null ratings
            highest_rated_b = []
            for book in top_books:
                author_names = [author.name for author in book.authors]
                highest_rated_b.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names  # Include author names as strings
                })
            return {"books": highest_rated_b, "total": 6}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="HR-1",
                error_message="Something went wrong while fetching highest rated books",
            )
    else:  # Use pagination for all books
        try:
            paginated_books = Book.query.options(defer(Book.file)).filter(Book.average_rating.isnot(None)).order_by(Book.average_rating.desc()).paginate(page=page, per_page=per_page, error_out=False)
            print(paginated_books.total)
            paginated_books_items = []
            for book in paginated_books.items:
                author_names = [author.name for author in book.authors]
                paginated_books_items.append({
                    "id": book.id,
                    "name": book.name,
                    "description": book.description,
                    "image": book.image,
                    "language": book.language,
                    "publication_date": book.publication_date,
                    "price": book.price,
                    "average_rating": book.average_rating,
                    "authors": author_names 
                })
            return {"books": paginated_books_items, "total": paginated_books.total}, HTTPStatus.OK
        except Exception as e:
            raise CustomError(
                status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
                error_code="HR-1",
                error_message="Something went wrong while fetching highest rated books",
            )

# from application.models import Book, Rating
# from sqlalchemy import func

# def create_rating(book_id, rating_value):
#     new_rating = Rating(book_id=book_id, rating=rating_value)
#     db.session.add(new_rating)
#     db.session.commit()

#     book = Book.query.get(book_id)
#     total_ratings = Rating.query.filter_by(book_id=book_id).count()
#     # Exclude newly inserted rating from sum
#     total_rating_value = Rating.query.filter_by(book_id=book_id).with_entities(func.sum(Rating.rating)).scalar() - rating_value

#     if total_ratings > 0:
#         book.average_rating = (total_rating_value + rating_value) / total_ratings
#     else:
#         book.average_rating = rating_value  # Set to new rating for first rating
#     db.session.commit()

#     return new_rating

@books.get('genres/<genre_id>')
@marshal_with(book_output_fields)
def get_books_by_genre(genre_id):
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    try:
        paginated_books = (
            Book.query.options(defer(Book.file)).join(BookGenre, Book.id == BookGenre.book_id)
            .join(Genre, Genre.id == BookGenre.genre_id)
            .filter(Genre.id == genre_id)
            .paginate(page=page, per_page=per_page, error_out=False)
        )
        if not paginated_books.items:
            return {'message': 'No books found for this genre'}, HTTPStatus.NOT_FOUND
        paginated_books_items = []
        for book in paginated_books.items:
            author_names = [author.name for author in book.authors]
            paginated_books_items.append({
                "id": book.id,
                "name": book.name,
                "description": book.description,
                "image": book.image,
                "language": book.language,
                "publication_date": book.publication_date,
                "price": book.price,
                "average_rating": book.average_rating,
                "authors": author_names 
            })
        return {"books": paginated_books_items, "total": paginated_books.total}, HTTPStatus.OK    
    except Exception as e:
        raise CustomError(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            error_code="BG-1",
            error_message="Something went wrong while fetching books by genre",
        )
    

@books.get('/<book_id>')
def get_book_by_id(book_id):
    book = Book.query.options(defer(Book.file)).get(book_id)
    
    if book is None:
        return jsonify({'message': 'Book not found'}), 404
    
    # Get all authors related to the book
    authors = [author.name for author in book.authors]
    
    # Get all genres related to the book
    genres = [genre.name for genre in book.genres]
    
    # Get all rating_reviews related to the book
    rating_reviews = []
    for review in book.rating_reviews:
        user = User.query.filter(User.id==review.user_id).first()
        rating_review_data = {
            'user_name': user.first_name,
            'rating': review.rating,
            'review': review.review,
            'created_on': review.created_on,
            'modified_on': review.modified_on
        }
        rating_reviews.append(rating_review_data)
    
    # Construct the response
    response = {
        'id': book.id,
        'name': book.name,
        'description': book.description,
        'image': book.image,
        # 'file': book.file,
        'language': book.language,
        'publication_date': book.publication_date,
        'price': book.price,
        'average_rating': book.average_rating,
        'authors': authors,
        'genres': genres,
        'rating_reviews': rating_reviews
    }
    
    return jsonify(response), 200


@books.get('/search')
def search_books():
    search_query = request.args.get('query')
    
    # Query the Book table for books whose names contain the search query
    search_results = Book.query.filter(or_(Book.description.ilike(f'%{search_query}%'),Book.name.ilike(f'%{search_query}%'))).limit(10).all()

    # Convert the search results to a list of dictionaries
    books_list = []
    for book in search_results:
        books_list.append({
            'id': book.id,
            'name': book.name,
            'description': book.description,
            # Add other relevant fields as needed
        })

    return jsonify(books_list)

@books.post('/advanced_search')
def advanced_search_books():
    """
    API endpoint to search for books based on user-provided criteria.

    Returns:
        JSON: Dictionary containing search results (books) and total count.
    """
    # Initialize empty query and filters
    query = Book.query
    filters = []

    data = request.json
    
    # Get search criteria from request parameters
    keywords = data.get('keywords')
    author_name = data.get('authorName')
    language = data.get('language')
    # # min_rating = data.get('rating')

    # Build filters based on provided criteria
    if keywords:
        words = keywords.split()
        for word in words:
            filters.append(or_(Book.description.ilike(f'%{word}%'),Book.name.ilike(f'%{word}%')))
        
    
        
    if author_name:
        filters.append(Book.authors.any(db.func.lower(Author.name).ilike(db.func.lower('%' + author_name + '%'))))
    if language:
        filters.append(Book.language == language)
    # # if min_rating:
    # #     filters.append(RatingReview.query.filter(RatingReview.book_id == Book.id).filter(RatingReview.rating >= int(min_rating)).exists())

    # # Publication date filter (assuming separate start and end date parameters)
    start_date = data.get('startDate')
    end_date = data.get('endDate')
    if start_date and end_date:
        datetime_object_s = datetime.strptime(start_date, '%d %b %Y %H:%M:%S %Z')
        datetime_object_e = datetime.strptime(end_date, '%d %b %Y %H:%M:%S %Z')
        
        fds = datetime.fromtimestamp(datetime_object_s.timestamp())
        fde = datetime.fromtimestamp(datetime_object_e.timestamp())

        filters.append(Book.publication_date >= fds)
        filters.append(Book.publication_date <= fde)

    # Genre filter
    genre = data.get('genre')
    if genre:
        filters.append(Book.genres.any(name=genre))

    # Apply filters to the query
    if filters:
        query = query.filter(*filters)

    # # Sort results based on selected option (assuming a 'sort' parameter)
    sort_by = data.get('sort')
    if sort_by == 'High Ratings':
        query = query.order_by(db.desc(Book.average_rating))
    elif sort_by == 'Price: Low to High':
        query = query.order_by(Book.price)
    elif sort_by == 'Price: High to Low':
        query = query.order_by(db.desc(Book.price))
    elif sort_by == 'Publication Date Oldest':
        query = query.order_by(Book.publication_date)
    elif sort_by == 'Publication Date Latest':
        query = query.order_by(db.desc(Book.publication_date))

    # # Paginate results (implement pagination logic if needed)
    # # ... (code for pagination omitted for brevity)

    # Execute the query and get results
    books = query.all()

    # Get total count of books matching the criteria (unpaginated)
    total_count = query.count()

    # Return JSON response with book data and total count
    return jsonify({
        'books': [book.as_dict() for book in books],
        'totalCount': total_count,
    }),200
    # return jsonify(data),200