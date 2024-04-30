import requests
def module_population(endpoint,body_data):
    url = "http://10.10.10.12:99/api/v1/module_status{}".format(endpoint)

    headers = {
    'Content-Type': 'application/json'
    }

    body = {
        'module_population':body_data
    }

    response = requests.post(url, headers=headers, data=body)
    print(response.status_code)
    if response.status_code == 200:
        return ("success",response.json())
    else:
        return ("failure",response.json())
