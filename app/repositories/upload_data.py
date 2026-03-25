import requests
import gzip
from constant.app_constant import AppConstants
import json
import os

def upload_data(endpoint,token,payload):
    url = "{}{}".format(AppConstants.BASE_URL, endpoint)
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

    
def upload_data_with_files(endpoint, token):
    url = "{}{}".format(AppConstants.BASE_URL, endpoint)
    headers = {
    'Content-Encoding': 'gzip',
    'Authorization': token,
    }

    """
    Upload multiple contractor images (JPG only).  
    Returns a dict keyed by contractor_id with each upload's outcome.
    """
    contractor_ids = ["MTNCON-FCB017ED"]
    # contractor_ids = ["MTNCON-03FD87CC","MTNCON-3CB6E1DD","MTNCON-9B4AD57F","MTNCON-50AD28B8","MTNCON-175AC3FF","MTNCON-220A95CE","MTNCON-12280BEF","MTNCON-32109C98","MTNCON-AF154DEF","MTNCON-C854D2AF","MTNCON-D3BC9FD4","MTNCON-D305C787","MTNCON-E70FCD86","MTNCON-EFCE4EED","MTNCON-FCB017ED"]
    results = {}

    for cid in contractor_ids:
        image_path = f"E://fast_pro/decision-hub/app/contractor_images/{cid}.png"

        if not os.path.exists(image_path):
            results[cid] = "Image not found"
            continue
        if not image_path.lower().endswith(".png"):
            results[cid] = "Not a PNG file—skipped"
            continue

        json_payload = json.dumps([{"contractor_id": cid}])
        compressed_json_bytes = gzip.compress(json_payload.encode("utf-8"))

        files = {
            "json_data": ("data.json.gz", compressed_json_bytes),
            "picture": (cid, open(image_path, "rb"),"image/png"),
        }

        response = requests.post(url, files=files, headers=headers)

        if response.status_code == 200:
            return "success", response.json()
        else:
            return "failure", f"{response.status_code}: {response.text}"
            
    return results


def open_image_as_bytes(image_path):
    try:
        with open(image_path, "rb") as f:
            return f.read()
    except Exception as e:
        print(f"Error reading image file: {e}")
        return None