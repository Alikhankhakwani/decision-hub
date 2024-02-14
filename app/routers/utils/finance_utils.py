import gzip
import json
import os
from datetime import date
from pathlib import Path
from helper.download_file import download_file


def get_finance_store_pro(db):
    try:
        cursor = db.cursor()
        query = "GHQ_WR_finance"
        cursor.execute(query)

        keys = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

        rows_json = []
        for row in rows:
            row_dict = {}
            for i, value in enumerate(row):
                # Convert boolean values to integers
                if isinstance(value, bool):
                    value = int(value)
                # Convert date objects to string
                elif isinstance(value, date):
                    value = value.isoformat()
                row_dict[keys[i]] = value
            rows_json.append(row_dict)

        downloads_path = str(Path.home() / "Downloads")
        file_path = os.path.join(downloads_path, "data.json.gz")
        with gzip.open(file_path, "wt", encoding="utf-8") as f:
            json.dump(rows_json, f, indent=4)

        download_file(file_path)
        return {"status": f"Data has been successfully inserted"}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
    finally:
        # Close the cursor and connection in a finally block
        cursor.close() if "cursor" in locals() else None
        db.close() if "cnxn" in locals() else None
