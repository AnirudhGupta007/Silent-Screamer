
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

db_name = os.getenv("temp_DB_NAME")
user = os.getenv("temp_USER")
password = os.getenv("temp_DB_PASS")
host = os.getenv("temp_HOST")
port = int(os.getenv("temp_PORT"))

def run_query(query):

    conn = psycopg2.connect(
            dbname=db_name,
            user=user,
            password=password,
            host=host,
            port=port
        )

    cur = conn.cursor()
    cur.execute(query)
    conn.commit()
  
    cur.close()
    conn.close()
    return "Query executed successfully"