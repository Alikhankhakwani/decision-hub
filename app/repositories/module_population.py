import requests
import gzip
from constant.app_constant import AppConstants
def module_population(endpoint,body_data,token):
    url = "{}{}{}".format(AppConstants.BASE_URL,"module_status/", endpoint)
    print("ACTUAL URL\t"+url)
    headers = {
    'Content-Type': 'application/json',
    'Content-Encoding': 'gzip',
    'Authorization': token,
    }
    gzipped_payload = gzip.compress(body_data.encode())

    response = requests.post(url, headers=headers, data=gzipped_payload)
    if response.status_code == 200:
        return ("success",response.json())
    else:
        return ("failure",response.json())
