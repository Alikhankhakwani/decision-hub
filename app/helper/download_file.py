import os
from fastapi.responses import FileResponse
from pathlib import Path

async def download_file():
    try:
        file_path = 'C:\\Users\\Administrator\\Downloads\\data.json.gz'
        return FileResponse(file_path, media_type='application/gzip', filename="data.json.gz")
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
