
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class Database:

    def __init__(self):
        self.connection = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password=os.getenv("MYSQL_PASSWORD"),
            database="student_db"
        )

        self.cursor = self.connection.cursor()

        print("MySQL Connected Successfully!")

    def close(self):
        self.cursor.close()
        self.connection.close()
