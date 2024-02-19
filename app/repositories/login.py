import requests
import os
import json

def get_api_token():
    url = "http://10.10.10.12:99/api/v1/login"
    payload = {'username': os.getenv("LOGIN_NAME"),'password': os.getenv("LOGIN_PASS")}
    response = requests.request("POST", url, data=payload)
    if response.status_code == 200:
        json_data = response.json()
        return json_data['api_token']
    else:
        return "failure"