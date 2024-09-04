import requests
import os
import time
from constant.app_constant import AppConstants
# Define a global variable to store the token and its expiration time


def get_api_token():
    
    url = "{}{}".format(AppConstants.BASE_URL,"login")
    payload = {'username': os.getenv("LOGIN_NAME"), 'password': os.getenv("LOGIN_PASS")}
    response = requests.post(url, data=payload)

    if response.status_code == 200:
        json_data = response.json()
        return json_data['api_token']
    else:
        return "failure"