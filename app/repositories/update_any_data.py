import requests
import gzip
import json

def update_any_data(endpoint, token, payload):
    url = "http://10.10.10.16:99/api/v1/{}".format(endpoint)
    headers = {
        'Content-Type': 'application/json',
        'Content-Encoding': 'gzip',
        'Authorization': token,
    }

    # Convert the payload (dictionary) to a JSON string
    json_payload = json.dumps([payload])

    # Compress the JSON string using gzip
    gzipped_payload = gzip.compress(json_payload.encode('utf-8'))

    print(gzipped_payload)

    # Send the POST request with the gzipped data
    response = requests.post(url, headers=headers, data=gzipped_payload)
    if response.status_code == 200:
        return ("success", response.json())
    else:
        return ("failure", response.json())
