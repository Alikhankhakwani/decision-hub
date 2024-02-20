import pyodbc

server = "192.168.2.1\\dhaerp"
database = "DHA"
username = "sa"
password = "islamabad3#4$"

SQLALCHEMY_DATABASE_URL = (
    f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password}"
)


def get_db():
    db = pyodbc.connect(SQLALCHEMY_DATABASE_URL)
    try:
        yield db
    finally:
        db.close()
