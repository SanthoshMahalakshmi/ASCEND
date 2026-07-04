import sqlite3

DATABASE_NAME = "ascend.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)

    print("Database connection established successfully.")

    return connection