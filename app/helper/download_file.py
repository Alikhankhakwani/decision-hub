import os

from pathlib import Path


async def download_file():
    try:
        file_path = "C:\\Users\\engro\\Downloads\\data.json.gz"
        return file_path
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
