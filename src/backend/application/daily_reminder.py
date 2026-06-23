import json
from httplib2 import Http


def send_reminder_to_users():
    """Google Chat incoming webhook quickstart."""
    url = "https://chat.googleapis.com/v1/spaces/AAAAtv7EDuE/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=gqKldtq2PewJbeTJWu30xzJ8ZWKleMWZ7H2EUBnxrG4"
    app_message = {"text": "Here is your daily reminder to read!"}
    message_headers = {"Content-Type": "application/json; charset=UTF-8"}
    http_obj = Http()
    response = http_obj.request(
        uri=url,
        method="POST",
        headers=message_headers,
        body=json.dumps(app_message),
    )
    print(response)