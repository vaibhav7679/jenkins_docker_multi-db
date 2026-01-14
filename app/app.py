from flask import Flask, request
import mysql.connector, os

app = Flask(__name__)

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS"),
    database=os.getenv("DB_NAME")
)

@app.route('/add', methods=['POST'])
def add():
    val = request.form['value']
    cur = db.cursor()
    cur.execute("INSERT INTO info (data) VALUES (%s)", (val,))
    db.commit()
    return "Data Inserted Successfully"

app.run(host='0.0.0.0', port=5000)

