import requests
import os
import time

# Define a global variable to store the token and its expiration time


def get_api_token():
    
    url = "http://10.10.10.16:99/api/v1/login"
    payload = {'username': os.getenv("LOGIN_NAME"), 'password': os.getenv("LOGIN_PASS")}
    response = requests.post(url, data=payload)

    if response.status_code == 200:
        json_data = response.json()
        return json_data['api_token']
    else:
        return "failure"