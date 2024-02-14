import os
from fastapi.responses import FileResponse
from pathlib import Path


def download_file(file_path):
    try:
        # Define the path to the downloads folder
        downloads_path = str(Path.home() / "Downloads")

        # Move the file to the downloads folder
        moved_file_path = os.path.join(downloads_path, os.path.basename(file_path))
        os.rename(file_path, moved_file_path)

        # Return the file as a FileResponse
        return FileResponse(
            moved_file_path,
            media_type="application/gzip",
            filename=os.path.basename(moved_file_path),
        )
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
