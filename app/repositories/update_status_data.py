import requests
import gzip
def update_status_data(module,token,payload):
    url = "http://10.10.10.16:99/api/v1/module_status/{}".format(module)
    print(url)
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
