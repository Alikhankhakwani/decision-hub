import gzip
import json
from datetime import date


def get_inventory_store_pro(db):
    try:
        cursor = db.cursor()

        # Define your SQL query as a string
        query = """
                GHQ_WR_legalcases
            """

        cursor.execute(query)

        # Fetch all rows at once
        rows = cursor.fetchall()

        # Define keys for each column
        keys = [
            "dte_name",
            "emp_name",
            "emp_cnic",
            "appointed_grade",
            "current_grade",
            "current_designation",
            "category",
            "sub_category",
            "emp_type",
            "joining_date",
            "contract_expiry_date",
            "qualification",
            "last_working_day",
        ]

        # Convert the rows to a list of dictionaries for JSON serialization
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

        # Write data to a JSON file
        with gzip.open("data.json.gz", "wt", encoding="utf-8") as f:
            json.dump(rows_json, f, indent=4)

        return {"message": "Data written to data.json.gz"}
    except Exception as e:
        return {"error": f"An error occurred: {e}"}
    finally:
        # Close the cursor and connection in a finally block
        cursor.close() if "cursor" in locals() else None
        db.close() if "cnxn" in locals() else None
