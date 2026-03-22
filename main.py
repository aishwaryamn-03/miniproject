from flask import Flask, render_template, request
import mysql.connector
from dotenv import load_dotenv
import os

app = Flask(__name__)

# Load .env
load_dotenv()

# DB Connection
def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection

# Initialize DB (optional if already created manually)
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100),
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

# Route: Show Form
@app.route('/')
def index():
    return render_template('feedback.html')

# Route: Submit Form
@app.route('/submit', methods=['POST'])
def submit():
    try:
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        conn = get_db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)"
        values = (name, email, message)

        cursor.execute(query, values)
        conn.commit()

        cursor.close()
        conn.close()

        return "Feedback stored successfully ✅"

    except Exception as e:
        return f"Error: {e}"

# Run app
if __name__ == '__main__':
    init_db()
    app.run(debug=True)