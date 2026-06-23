from werkzeug.exceptions import HTTPException
from flask import make_response, jsonify

class CustomError(HTTPException):
    def __init__(self, status_code, error_code, error_message):
        res = {"error_code" : error_code, "error_message" : error_message}
        self.response = make_response(jsonify(res), status_code)