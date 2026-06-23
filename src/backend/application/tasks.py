from datetime import datetime
from celery import shared_task
from application.daily_reminder import send_reminder_to_users
from application.models import OwnedBook, UserBookAccess
from application.database import db




@shared_task(ignore_result=True)
def daily_reminder():
    send_reminder_to_users()
    return "OK"

@shared_task(ignore_result=False)
def update_last_touched(user_id,book_id):
    ub_obj = UserBookAccess.query.filter(UserBookAccess.book_id == book_id,UserBookAccess.user_id==user_id).first()
    
    print('ub_obj',ub_obj)
    if ub_obj:
        ub_obj.last_touched = datetime.now()
    else:
        uo_obj = OwnedBook.query.filter(OwnedBook.book_id == book_id,OwnedBook.user_id==user_id).first()
        uo_obj.last_touched = datetime.now()
    db.session.commit()
    return "UPDATED DATABASE"
    