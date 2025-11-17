from astrapy import DataAPIClient, Database


def connect_to_db(token: str, endpoint: str) -> Database:
    client = DataAPIClient(token)
    database = client.get_database_by_api_endpoint(endpoint)
    return database
