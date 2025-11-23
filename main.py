import os
from connect import connect_to_db
from dotenv import load_dotenv
from astrapy.info import CreateTableDefinition, ColumnType, VectorServiceOptions
from astrapy.exceptions import DataAPIResponseException
from astrapy.data_types import *

load_dotenv()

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

user_profile_schema = {
    "columns": {
        "username": {"type": "text"},
        "user_profile": {"type": "text"}
    },
    "primaryKey": {
        "partitionBy": ["username"],
        "partitionSort": {}
    }
}

user_prefs_schema = {
    "columns": {
        "username": {"type": "text"},
        "pref_type": {"type": "text"},
        "pref_value": {"type": "text"}
    },
    "primaryKey": {
        "partitionBy": ["username", "pref_type"],
        "partitionSort": {}
    }
}

friendship_schema = {
    "columns": {
        "username": {"type": "text"},
        "friend": {"type": "text"},
        "since_date": {"type": "date"}
    },
    "primaryKey": {
        "partitionBy": ["username", "friend"],
        "partitionSort": {}
    }
}

db = connect_to_db(os.getenv("DB_TOKEN"), os.getenv("ENDPOINT"))

db.use_keyspace("default_keyspace")
user_table = db.get_table("users")

user_table.insert_many([{"username": "z666", "email": "z666@kmail.kng","job_title": "Cashier", "location": "Vienna", "join_date": DataAPIDate(2025, 11, 10)},
                   {"username": "cynosaur", "email": "cynosaur@kmail.kng","job_title": "Artist", "location": "Manila", "join_date": DataAPIDate(2025, 11, 17)},
                        {"username": "kavabunga", "email": "kavabunga@kmail.kng","job_title": "Artist", "location": "Kiev", "join_date": DataAPIDate(2025, 11, 19)}])

user_prof_table = db.create_table("user_profiles", definition=user_profile_schema, if_not_exists=True)
user_prof_table.insert_many([{"username": "riftwalkr", "user_profile": "{'age': 23, 'interest': 'computers'}"},
                            {"username": "z666", "user_profile": "{'age': 22, 'interest': 'overwatch'}"},
                             {"username": "cynosaur", "user_profile": "{'age': 24, 'interest': 'art'}"},
                             {"username": "kavabunga", "user_profile": "{'age': 24, 'interest': 'hot men'}"}])

user_prefs_table = db.create_table("user_preferences", definition=user_prefs_schema, if_not_exists=True)
user_prefs_table.insert_many([{"username": "riftwalkr", "pref_type": "theme", "pref_value": "dark"},
                             {"username": "riftwalkr", "pref_type": "notifications", "pref_value": "disabled"}])

friendship_table = db.create_table("friends", definition=friendship_schema, if_not_exists=True)
friendship_table.insert_many([{"username": "riftwalkr", "friend": "z666", "since_date": DataAPIDate(2025, 11, 21)},
                              {"username": "riftwalkr", "friend": "kavabunga", "since_date": DataAPIDate(2025, 11, 21)},
                              {"username": "riftwalkr", "friend": "cynosaur", "since_date": DataAPIDate(2025, 11, 21)},
                              {"username": "z666", "friend": "cynosaur", "since_date": DataAPIDate(2025, 11, 21)}])

