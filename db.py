import mysql.connector
import os
from dotenv import load_dotenv

db = mysql.connector.connect(
    host = os.getenv('DB_HOST'),
    user = os.getenv('DB_USER'),
    password = os.getenv('DB_PASSSWORD'),
    db_name = os.getenv('DB_NAME')
)
mycursor = db.cursor()