import json
import os
from httplib2 import Http


def send_reminder_to_users():
    """Google Chat incoming webhook quickstart."""
    url = os.environ["GOOGLE_CHAT_WEBHOOK_URL"]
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