from flask import Flask, request
import mysql.connector
import os

app = Flask(__name__)

@app.route('/')
def index():
    conn = mysql.connector.connect(
        host=os.environ['DB_HOST'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD'],
        database=os.environ['DB_NAME']
    )
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    conn.close()
    return f"Users count: {count}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)