import requests
import gzip
def module_population(endpoint,body_data,token):
    url = "http://10.10.10.12:99/api/v1/module_status/{}".format(endpoint)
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
