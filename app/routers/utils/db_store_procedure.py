import json
from datetime import date

def get_store_pro(db, procedure_name: str):
    try:
        cursor = db.cursor()
        query = procedure_name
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

        print("Data has been successfully called through store procedure")
        print(rows_json)
        return ("success",json.dumps(rows_json))
    
    except Exception as e:
        return ("failure" , {e})
    
    finally:
        cursor.close() if "cursor" in locals() else None
        db.close() if "cnxn" in locals() else None