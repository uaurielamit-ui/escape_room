import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel ,Field
import data
app = FastAPI()

def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        port = 3306,
        password = "project",
        database = "escape_room_db"
    )

def create_tables():
    connection = get_connection()
    try:
        cursor =connection.cursor()
        for i in data.TABLES:
            cursor.execute(i)
            connection.commit()
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        connection.close()
        print("tables added")

create_tables()


