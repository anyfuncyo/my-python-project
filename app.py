import os
import time
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_db_connection():
    for _ in range(10):
        try:
            return psycopg2.connect(
                host=os.environ['DB_HOST'],
                database=os.environ['DB_NAME'],
                user=os.environ['DB_USERNAME'],
                password=os.environ['DB_PASSWORD'],
                port=5432
            )
        except psycopg2.OperationalError:
            print("Database not ready, retrying...")
            time.sleep(2)
    raise Exception("Could not connect to database after retries")

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        'CREATE TABLE IF NOT EXISTS hits (id serial PRIMARY KEY, count integer);'
    )

    cur.execute('SELECT count FROM hits WHERE id = 1;')
    if cur.fetchone() is None:
        cur.execute('INSERT INTO hits (id, count) VALUES (1, 0);')

    conn.commit()
    cur.close()
    conn.close()

@app.route('/')
def hello():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute('UPDATE hits SET count = count + 1 WHERE id = 1;')
    cur.execute('SELECT count FROM hits WHERE id = 1;')
    hits = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return f"<h1>Hello!</h1><p>This page has been viewed <b>{hits}</b> times.</p>"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
