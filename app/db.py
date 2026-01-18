import os
import psycopg

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:kevin@localhost:5432/postgres"
)

def get_connection():
    return psycopg.connect(DATABASE_URL)
