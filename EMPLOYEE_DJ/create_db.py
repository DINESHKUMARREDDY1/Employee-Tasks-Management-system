import MySQLdb
import os
from dotenv import load_dotenv

load_dotenv()

# Database credentials from settings (hardcoded here as they are in settings.py)
db_user = 'root'
db_password = 'root'
db_host = '127.0.0.1'
db_port = 3306
db_name = 'employee_management_db'

try:
    conn = MySQLdb.connect(user=db_user, passwd=db_password, host=db_host, port=db_port)
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
    print(f"Database '{db_name}' created or already exists.")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error creating database: {e}")
