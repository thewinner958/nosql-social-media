import os
from connect import connect_to_db
from dotenv import load_dotenv
from astrapy.info import CreateTableDefinition, ColumnType, VectorServiceOptions
from astrapy.exceptions import DataAPIResponseException
from astrapy.data_types import *

load_dotenv()


db = connect_to_db(os.getenv("DB_TOKEN"), os.getenv("ENDPOINT"))
user_schema = {
    "columns": {
        "username": {"type": "text"},
        "email": {"type": "text"},
        "job_title": {"type": "text"},
        "location": {"type": "text"},
        "join_date": {"type": "date"}
    },
    "primaryKey": {
        "partitionBy": ["username", "email"],
        "partitionSort": {"job_title": 1, "location": 1}
    }
}
db.use_keyspace("default_keyspace")
table = db.get_table("users")

table.insert_one({"username": "riftwalkr", "email": "riftwalkr@kmail.kng","job_title": "Student", "location": "Sofia", "join_date": DataAPIDate(2025, 11, 8)})

