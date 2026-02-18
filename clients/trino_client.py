import trino 
from flask import current_app 

def get_trino_connection():
    trino.dbapi.connect(
        host=current_app.config["TRINO_HOST"],
        port=current_app.config["TRINO_PORT"],
        user=current_app.config["TRINO_USER"],
        catalog=current_app.config["TRINO_CATALOG"],
        schema=current_app.config["TRINO_SCHEMA"]
    )