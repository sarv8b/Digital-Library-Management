import re
from flask import jsonify, request
from flask_jwt_extended import create_access_token
from flask_restful import Resource, Api,fields, marshal_with, reqparse
from application.exception_handler import CustomError
from http import HTTPStatus
from application.database import db
from application.models import User
from werkzeug.security import generate_password_hash

api = Api()

reg_exp = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'

output_fields = {
    "id" :  fields.String,
    "email" : fields.String,
    "phone_no" : fields.String,
    "first_name" : fields.String,
    "last_name" : fields.String
}

create_user_parser = reqparse.RequestParser()
create_user_parser.add_argument('email')
create_user_parser.add_argument('first_name')
create_user_parser.add_argument('last_name')
create_user_parser.add_argument('password')
create_user_parser.add_argument('phone_no', type=str, required=True)

update_user_parser = reqparse.RequestParser()
update_user_parser.add_argument('email')
update_user_parser.add_argument('address')
update_user_parser.add_argument('phone_no')

def validate_email(email):
    if (email is None) or (not re.fullmatch(reg_exp, email)):
        raise CustomError(
            status_code=400,
            error_code="U-C-1",
            error_message="Invalid email"
        )


class UserApi(Resource):
    @marshal_with(output_fields)
    def get(self, userid_):
        print("GEt userid", userid_)
        status = HTTPStatus.OK
        user = None
        q = request.args.get('q')
        print("baba blacksheep",q)
        try:
            user = User.query.filter_by(id=userid_).first()
            print("USER : " , user)
        except Exception as e:
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-R-1", error_message="Something went wrong")
            
        
        if user == None :
            raise CustomError(status_code=HTTPStatus.NOT_FOUND, error_code="U-R-2", error_message="User with given Id not found")
           

        return user,status

    def put(self, userid_):
        print("PUT userid", userid_)

        try:
            user = User.query.filter_by(id=userid_).first()
        except Exception as e:
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-U-1", error_message="Something went wrong, user not found")
        if user is None:
            raise CustomError(status_code=HTTPStatus.NOT_FOUND, error_code="U-U-2", error_message="User with given Id not found")

        return {"userid" : userid_}

    
    def post(self):
        print("POST userid")
        args = create_user_parser.parse_args()
        email = args.get("email", None)
        first_name = args.get("first_name", None)
        last_name = args.get("last_name", None)
        password = args.get("password", None)
        phone_no = args.get("phone_no", None)

        validate_email(email)
        if first_name is None :
            raise CustomError(status_code=400, error_code="U-C-2", error_message="first_name is required")
        if last_name is None :
            raise CustomError(status_code=400, error_code="U-C-3", error_message="last_name is required")
        if password is None :
            raise CustomError(status_code=400, error_code="U-C-4", error_message="password is required")
        if phone_no is None :
            raise CustomError(status_code=400, error_code="U-C-5", error_message="phone is required")
        
        try:
            # user = User.query.filter_by(email=email,phone_no=phone_no).first()
            user = User.query.filter((User.email == email) | (User.phone_no == phone_no)).first()
        except:
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-C-6", error_message="User not registered, something went wrong.")
        if user :
            raise CustomError(status_code=400, error_code="U-C-5", error_message="Phone or email already taken, try a different one")
        
        new_user = User(email=email,phone_no=phone_no,first_name=first_name,last_name=last_name,password=generate_password_hash(password))
        try:
            db.session.add(new_user)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-C-6", error_message="User not registered, something went wrong.")
        access_token = create_access_token(identity=new_user)
        response = jsonify({"message": "Registered successfully!", "user" : new_user.as_dict(),"token" : access_token})
        return response
    

    def delete(self, userid_):
        print("DELETE userid", userid_)
        try:
            user = User.query.filter_by(id=userid_).first()
        except Exception as e:
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-D-1", error_message="Something went wrong, user not found")
        if user is None:
            raise CustomError(status_code=HTTPStatus.NOT_FOUND, error_code="U-D-2", error_message="User with given Id not found")
        
        try:
            db.session.delete(user)
            db.session.commit()
        except Exception as e :
            db.session.rollback()
            raise CustomError(status_code=HTTPStatus.INTERNAL_SERVER_ERROR, error_code="U-D-3", error_message="User not deleted, something went wrong.")
        return "", 200
    
api.add_resource(UserApi, '/users/register', '/users/<string:userid_>')