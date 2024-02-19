import requests
import os
import time

# Define a global variable to store the token and its expiration time
cached_token = None
token_expiration = 0

def get_api_token():
    global cached_token, token_expiration

    if cached_token is not None and time.time() < token_expiration:
        return cached_token

    url = "http://10.10.10.12:99/api/v1/login"
    payload = {'username': os.getenv("LOGIN_NAME"), 'password': os.getenv("LOGIN_PASS")}
    response = requests.post(url, data=payload)

    if response.status_code == 200:
        json_data = response.json()
        cached_token = json_data['api_token']
        token_expiration = time.time() + 3600
        return cached_token
    else:
        return "failure"