import os
import string
import random
import mysql.connector
from flask import Flask, request, redirect, render_template  # <-- 1. CHANGED THIS LINE
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# --- (Database connection code stays exactly the same) ---

DB_HOST = os.environ.get('DB_HOST')
DB_USER = os.environ.get('DB_USER')
DB_PASS = os.environ.get('DB_PASSWORD')
DB_NAME = os.environ.get('DB_NAME')

def get_db_connection():
    """Establishes a connection to the MySQL database."""
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME
    )

def init_db():
    """Creates the 'urls' table if it doesn't already exist."""
    print("Attempting to initialize database...")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                short_code VARCHAR(10) PRIMARY KEY,
                long_url TEXT NOT NULL
            )
        """)
        conn.commit()
        cursor.close()
        conn.close()
        print("Database initialized successfully.")
    except mysql.connector.Error as err:
        print(f"Error initializing database: {err}")
        pass

def generate_short_code(length=6):
    """Generates a random alphanumeric short code."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# --- (This is the main function we are changing) ---

@app.route('/', methods=['GET', 'POST'])
def index():
    """Main page to shorten a URL."""
    
    short_url_result = None 

    if request.method == 'POST':
        long_url = request.form['url']
        if not long_url:
            return "Error: No URL provided.", 400

        short_code = generate_short_code()
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO urls (short_code, long_url) VALUES (%s, %s)", 
                (short_code, long_url)
            )
            conn.commit()
            cursor.close()
            conn.close()
            
            host_url = request.host_url
            short_url_result = f"{host_url}{short_code}"
            
        except mysql.connector.Error as err:
            return f"Database error: {err}", 500

    # This line tells Flask to render the index.html file
    # and pass the 'short_url_result' variable to it.
    return render_template("index.html", short_url=short_url_result)

@app.route('/<short_code>', methods=['GET'])
def redirect_to_url(short_code):
    """Looks up the short code and redirects to the long URL."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT long_url FROM urls WHERE short_code = %s", (short_code,))
        result = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if result:
            return redirect(result['long_url'])
        else:
            return "Short URL not found.", 404
            
    except mysql.connector.Error as err:
        return f"Database error: {err}", 500

if __name__ == '__main__':
    init_db()
    # We add debug=True so the server restarts automatically when you save changes.
    app.run(host='0.0.0.0', port=5000, debug=True)