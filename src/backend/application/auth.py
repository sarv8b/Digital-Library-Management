from datetime import datetime, timedelta, timezone
import json
from flask import Blueprint, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, get_jwt, get_jwt_identity, get_csrf_token, set_access_cookies, unset_jwt_cookies
from application.models import User
from werkzeug.security import check_password_hash

auth = Blueprint('auth', __name__)
jwt = JWTManager()
# CORS(auth)

# Authentication using JWT APIs

# @auth.after_request
# def refresh_expiring_jwts(response):
#     try:
#         exp_timestamp = get_jwt()["exp"]
#         now = datetime.now(timezone.utc)
#         target_timestamp = datetime.timestamp(now + timedelta(minutes=30))
#         if target_timestamp > exp_timestamp:
#             access_token = create_access_token(identity=get_jwt_identity())
#             set_access_cookies(response, access_token)
#         return response
#     except (RuntimeError, KeyError):
#         # Case where there is not a valid JWT. Just return the original response
#         return response

@auth.post('/login')
def login_user():
    if not request.is_json:
        return jsonify({"message": "Missing JSON in request"}), 400

    email_or_phone = request.json.get('emailOrPhone', None)
    password = request.json.get('password', None)

    email = None
    phone = None
    if "@" in email_or_phone :
        email = email_or_phone
    else :
        phone = email_or_phone

    
    if not email_or_phone or not password:
        return jsonify({"message": "Missing credentials"}), 400

    # Validate the email or phone and password
    user = User.query.filter((User.email == email) | (User.phone_no == phone)).first()

    if not user :
        return jsonify({"message": "User with given phone or email, does not exist"}), 401
    if not check_password_hash(user.password,password):
        if not user.password==password:
            return jsonify({"message": "Incorrect password"}), 401
    
    if not user.is_active:
         return jsonify({"message": "Your account is inactive. Please contact Admin."}), 401
        

    # Create an access token
    access_token = create_access_token(identity=user)
    response = jsonify({"message": "login successful", "user" : user.as_dict(),"token" : access_token})
    return response

@auth.post('/logout')
def logout():
    response = jsonify({"message": "logout successful"})
    # unset_jwt_cookies(response)
    return response

# JWT callback functions

@jwt.user_identity_loader
def user_identity_lookup(user):
    return user.id

@jwt.user_lookup_loader
def user_lookup_callback(_jwt_header, jwt_data):
    identity = jwt_data["sub"]
    return User.query.filter_by(id=identity).one_or_none()

@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_data):
        return jsonify({"message": "Token has expired", "error": "token_expired"}), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return (
            jsonify(
                {"message": "Signature verification failed", "error": "invalid_token"}
            ),
            401,
        )

@jwt.unauthorized_loader
def missing_token_callback(error):
        return (
            jsonify(
                {
                    "message": "Request does not contain valid token",
                    "error": "authorization_header",
                }
            ),
            401,
        )