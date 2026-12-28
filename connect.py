# connect.py
import mysql.connector
from color import *
from dotenv import load_dotenv
import os

load_dotenv()

# importing the .env variables
db_host = os.getenv("DB_HOST")
db_user = os.getenv("DB_USER")
db_port = int(os.getenv("DB_PORT"))
db_password = os.getenv("DB_PASSWORD")
db_database = os.getenv("DB_DATABASE")


def database_connect():
    try:
        db = mysql.connector.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password,
            database=db_database,
        )
        print(f"{green}database connection successful !{reset}")
        return db
    except mysql.connector.Error as err:
        print(f"{red}error in connecting the database .. : {err}{reset}")
        return None
    except Exception as general_error:
        print(f"{red}general error : {general_error}{reset}")
        return None


# Initialize the shared database connection instance here
db = database_connect()
if db is None:
    print(f"{red}error in connection : connect.py{reset}")
    exit(0)
