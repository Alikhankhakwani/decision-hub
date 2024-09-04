import requests
import gzip
from constant.app_constant import AppConstants
def update_status_data(module,token,payload):
    url = "{}{}".format(AppConstants.BASE_URL, module)
    headers = {
    'Content-Type': 'application/json',
    'Content-Encoding': 'gzip',
    'Authorization': token,
    }
    gzipped_payload = gzip.compress(payload.encode())
    response = requests.post(url, headers=headers, data=gzipped_payload)
    if response.status_code == 200:
        return ("success",response.json())
    else:
        return ("failure",response.json())
