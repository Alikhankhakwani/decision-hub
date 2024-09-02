import json
from datetime import date

def set_gzip_update(status: str, timeline: str, progress:float):
    try:

        body_json = [{
    "module_population": status,
    "timeline": timeline,
    "progress": progress
        }]
        print("Data has been successfully created with gzip")
        return ("success",json.dumps(body_json))
    
    except Exception as e:
        return ("failure" , {e})