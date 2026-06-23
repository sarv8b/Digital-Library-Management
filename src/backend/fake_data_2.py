from main import app
from faker.providers import date_time
from application.models import *
from application.database import db 
from werkzeug.security import generate_password_hash
from faker import Faker
from random import randint, choice, random, sample, uniform
from datetime import datetime, timedelta

with app.app_context():
    fake = Faker()
    fake.add_provider(date_time)

    def generate_fake_users(num_users):
        users = []
        for _ in range(num_users):
            phone_no = ''.join([str(randint(0, 9)) for _ in range(10)])
            premium_flag = fake.boolean(chance_of_getting_true=20)
            user = User(
                email=fake.email(),
                phone_no=phone_no,
                password=fake.password(),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                role='User',
                is_active=fake.boolean(chance_of_getting_true=90),
                premium_user=premium_flag,
                premium_started=fake.date_time_between(start_date='-1y', end_date='now') if premium_flag else None,
                premium_expiration=fake.date_time_between(start_date='now', end_date='+1y') if premium_flag else None
            )
            users.append(user)
        db.session.add_all(users)
        db.session.commit()

    def generate_fake_books(num_books):
        books = []
        for _ in range(num_books):
            price = round(uniform(5, 50), 2)
            average_rating = round(random() * 5, 1)
            book = Book(
                name=fake.sentence(nb_words=3),
                description=fake.paragraph(),
                language=choice(['English', 'Spanish', 'French', 'German']),
                publication_date=fake.date_time_between(start_date='-5y', end_date='now'),
                price=price,
                file='\n'.join(fake.paragraphs(nb=10000)),
                average_rating=average_rating
            )
            books.append(book)
        db.session.add_all(books)
        db.session.commit()

    # def generate_fake_genres(num_genres):
    #     genres = []
    #     for _ in range(num_genres):
    #         genre = Genre(
    #             name=fake.word(),
    #             description=fake.paragraph()
    #         )
    #         genres.append(genre)
    #     db.session.add_all(genres)
    #     db.session.commit()
    book_genres = [
    ("Fiction", "Literary works of imagination, often involving a narrative."),
    ("Nonfiction", "Literature based on fact, such as biography, history, and reference."),
    ("Mystery", "Narratives in which a detective (either professional or amateur) investigates and solves a crime."),
    ("Thriller", "Suspenseful stories that keep readers on the edge of their seats."),
    ("Romance", "Love stories that typically focus on the romantic relationships of the main characters."),
    ("Science Fiction", "Speculative fiction based on imagined future scientific or technological advances."),
    ("Fantasy", "Narratives set in imaginary worlds featuring magic, mythical creatures, and epic adventures."),
    ("Horror", "Stories intended to evoke fear, dread, or terror in readers."),
    ("Historical Fiction", "Fictional stories set in the past, often featuring real historical events or figures."),
    ("Biography", "Accounts of the lives of real people, written by someone else."),
    ("Memoir", "Personal accounts of specific events or periods in the author's life."),
    ("Self-Help", "Books offering guidance or advice on personal growth, success, and well-being.")]
     

    # Function to generate actual book genres
    def generate_actual_book_genres():
        for name, description in book_genres:
            genre = Genre(
                name=name,
                description=description
            )
            db.session.add(genre)
        db.session.commit()

    def generate_fake_authors(num_authors):
        authors = []
        for _ in range(num_authors):
            author = Author(
                name=fake.name()
            )
            authors.append(author)
        db.session.add_all(authors)
        db.session.commit()

    def associate_books_with_genres():
        books = db.session.query(Book).all()
        genres = db.session.query(Genre).all()
        for book in books:
            num_genres = randint(1, 3)
            book.genres.extend(sample(genres, num_genres))
        db.session.commit()

    def associate_books_with_authors():
        books = db.session.query(Book).all()
        authors = db.session.query(Author).all()
        for book in books:
            num_authors = randint(1, 2)
            book.authors.extend(sample(authors, num_authors))
        db.session.commit()

    def generate_fake_user_book_accesses(num_accesses):
        users = db.session.query(User).all()
        books = db.session.query(Book).all()
        for _ in range(num_accesses):
            user = choice(users)
            book = choice(books)
            access_started = fake.date_time_between(start_date='-1y', end_date='now')
            access_expiration = access_started + timedelta(days=randint(1, 30))
            last_touched = fake.date_time_between(start_date=access_started, end_date=access_expiration)
            user_book_access = UserBookAccess(
                user_id=user.id,
                book_id=book.id,
                access_started=access_started,
                access_expiration=access_expiration,
                last_touched=last_touched
            )
            db.session.add(user_book_access)
        db.session.commit()

    def generate_fake_owned_books(num_owned_books):
        users = db.session.query(User).all()
        books = db.session.query(Book).all()
        for _ in range(num_owned_books):
            user = choice(users)
            book = choice(books)
            buy_date = fake.date_time_between(start_date='-1y', end_date='now')
            last_touched = fake.date_time_between(start_date=buy_date, end_date='now')
            owned_book = OwnedBook(
                user_id=user.id,
                book_id=book.id,
                buy_date=buy_date,
                payment_status=choice(['Paid']),
                last_touched=last_touched
            )
            db.session.add(owned_book)
        db.session.commit()

    def generate_fake_rating_reviews(num_reviews):
        users = db.session.query(User).all()
        books = db.session.query(Book).all()
        for _ in range(num_reviews):
            user = choice(users)
            book = choice(books)
            rating = randint(1, 5)
            review = fake.paragraph() if random() < 0.8 else None
            rating_review = RatingReview(
                user_id=user.id,
                book_id=book.id,
                rating=rating,
                review=review
            )
            db.session.add(rating_review)
        db.session.commit()

    if __name__ == '__main__':
        generate_fake_users(40)
        generate_fake_books(200)
        # generate_fake_genres(10)
        generate_actual_book_genres()
        generate_fake_authors(180)
        associate_books_with_genres()
        associate_books_with_authors()
        generate_fake_user_book_accesses(200)
        generate_fake_owned_books(100)
        generate_fake_rating_reviews(400)

        print("Fake data generated successfully!")
