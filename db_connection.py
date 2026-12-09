
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    try:
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT")
        )

        print("Successfully connected to PostgreSQL!")
        return connection

    except Exception as error:
        print("Database connection failed:", error)
        return None


if __name__ == "__main__":
    conn = get_connection()

    if conn:
        conn.close()
        print("Database connection closed.")
