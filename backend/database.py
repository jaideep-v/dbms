import mysql.connector
from mysql.connector import pooling

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "2007",
    "database": "flight",
    "pool_name": "flight_pool",
    "pool_size": 5,
}

connection_pool = pooling.MySQLConnectionPool(**DB_CONFIG)


def get_db():
    """Get a connection from the pool. Use as a context manager or call .close()."""
    conn = connection_pool.get_connection()
    try:
        yield conn
    finally:
        conn.close()
