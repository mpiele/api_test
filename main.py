import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

host = os.getenv("DB_HOST")
database = os.getenv("DB_NAME")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
port = os.getenv("DB_PORT")

print("Host:", host)
print("Database:", database)
print("User:", user)
print("Port:", port)

try:
    conn = psycopg2.connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port
    )

    print("✅ Connected to Supabase PostgreSQL!")

    cursor = conn.cursor()
    cursor.execute("SELECT version();")

    version = cursor.fetchone()
    print(version[0])

    cursor.close()
    conn.close()

except Exception as e:
    print("❌ Connection failed:")
    print(e)