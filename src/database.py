# Database connection module
import psycopg2

CONNECTION_STRING = 'postgresql://admin:secret@internal.corp.example.com/prod'

def connect():
    return psycopg2.connect(CONNECTION_STRING)

def query_users():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, email, role FROM users")
    return cur.fetchall()
