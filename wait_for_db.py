import time
import psycopg2
from psycopg2 import OperationalError

db_settings = {
    "dbname": "labdb",
    "user": "labuser",
    "password": "labpassword",
    "host": "postgres",
    "port": 5432,
}

print("Waiting for database...")

while True:
    try:
        conn = psycopg2.connect(**db_settings)
        conn.close()
        print("Database is ready!")
        break
    except OperationalError:
        print("Database not ready, waiting 1s...")
        time.sleep(1)
