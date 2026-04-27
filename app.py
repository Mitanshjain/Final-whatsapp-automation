# import os, requests
# from flask import Flask, request, render_template, redirect, url_for, session, send_file
# from datetime import datetime
# from pyngrok import ngrok
# from routes.query import query_bp
# from config import WHATSAPP_TOKEN, PHONE_NUMBER_ID

# app = Flask(__name__)
# app.secret_key = 'automation'
# app.register_blueprint(query_bp)

# PUBLIC_URL = None

# def start_ngrok():
#     global PUBLIC_URL
#     PUBLIC_URL = ngrok.connect(5000).public_url
#     print(f"✅ NGROK URL: {PUBLIC_URL}")

# def send_whatsapp_message(to, message):
#     requests.post(
#         f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages",
#         headers={"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"},
#         json={"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": message}}
#     )

# @app.route('/')
# def home(): return render_template('login.html', tab='login')

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'GET': return render_template('login.html', tab='register')
#     name, number = request.form.get('name'), request.form.get('number')
#     password, confirm = request.form.get('password'), request.form.get('confirm_password')
#     if not all([name, number, password]):
#         return render_template('login.html', tab='register', error="All fields required")
#     if password != confirm:
#         return render_template('login.html', tab='register', error="Passwords do not match")
#     session.update({'user': name, 'number': number, 'last_login': datetime.now().strftime('%Y-%m-%d %H:%M:%S')})
#     try: send_whatsapp_message(number, f"🎉 Hello {name}, Registration Successful!")
#     except Exception as e: print("WhatsApp Error:", e)
#     return redirect(url_for('dashboard'))

# @app.route('/login', methods=['POST'])
# def login():
#     number = request.form.get('number')
#     session.update({'user': number, 'number': number, 'last_login': datetime.now().strftime('%Y-%m-%d %H:%M:%S')})
#     try: send_whatsapp_message(number, "✅ Login Successful!")
#     except Exception as e: print("WhatsApp Error:", e)
#     return redirect(url_for('query_bp.query_page'))

# @app.route('/dashboard')
# def dashboard():
#     return render_template('dashboard.html', name=session.get('user'),
#                            number=session.get('number'), last_login=session.get('last_login'))

# @app.route('/logout')
# def logout(): session.clear(); return redirect('/')

# @app.route('/download_pdf/<filename>')
# def download_pdf(filename):
#     pdf_path = os.path.join("static", filename)
#     return send_file(pdf_path, as_attachment=True) if os.path.exists(pdf_path) else "No PDF available"

# @app.route('/send_pdf')
# def send_pdf():
#     try:
#         number = session.get('number')
#         link   = f"{PUBLIC_URL}/download_pdf/{session.get('pdf_filename', 'output.pdf')}"
#         send_whatsapp_message(number, f"📄 Download your PDF:\n{link}")
#         return "✅ Sent on WhatsApp"
#     except Exception as e: return str(e)

# if __name__ == '__main__':
#     start_ngrok()
#     app.run(debug=False, host="0.0.0.0", port=5000)



import os, requests, hashlib
from flask import Flask, request, render_template, redirect, url_for, session, send_file
from datetime import datetime
from pyngrok import ngrok
from routes.query import query_bp
from config import WHATSAPP_TOKEN, PHONE_NUMBER_ID, DB_CONFIG
import mysql.connector

app = Flask(__name__)
app.secret_key = 'automation'
app.register_blueprint(query_bp)

PUBLIC_URL = None

# ── DB helper ──────────────────────────────────────────────
def get_db():
    return mysql.connector.connect(**DB_CONFIG)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_users_table():
    """Create users table if not exists"""
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id          INT AUTO_INCREMENT PRIMARY KEY,
                name        VARCHAR(100)        NOT NULL,
                number      VARCHAR(20)  UNIQUE NOT NULL,
                password    VARCHAR(64)         NOT NULL,
                created_at  DATETIME    DEFAULT CURRENT_TIMESTAMP,
                last_login  DATETIME    DEFAULT NULL
            )
        """)
        db.commit()
        cursor.close(); db.close()
        print("✅ Users table ready")
    except Exception as e:
        print(f"❌ DB init error: {e}")

# ── Ngrok ──────────────────────────────────────────────────
def start_ngrok():
    global PUBLIC_URL
    PUBLIC_URL = ngrok.connect(5000).public_url
    print(f"✅ NGROK URL: {PUBLIC_URL}")

# ── WhatsApp ───────────────────────────────────────────────
def send_whatsapp_message(to, message):
    requests.post(
        f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages",
        headers={"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"},
        json={"messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": message}}
    )

# ── Routes ─────────────────────────────────────────────────
@app.route('/')
def home(): return render_template('login.html', tab='login')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('login.html', tab='register')

    name     = request.form.get('name', '').strip()
    number   = request.form.get('number', '').strip()
    password = request.form.get('password', '')
    confirm  = request.form.get('confirm_password', '')

    if not all([name, number, password]):
        return render_template('login.html', tab='register', error="All fields are required")
    if password != confirm:
        return render_template('login.html', tab='register', error="Passwords do not match")

    try:
        db     = get_db()
        cursor = db.cursor()

        # Check if number already registered
        cursor.execute("SELECT id FROM users WHERE number = %s", (number,))
        if cursor.fetchone():
            cursor.close(); db.close()
            return render_template('login.html', tab='register', error="This number is already registered. Please login.")

        # Save new user
        cursor.execute(
            "INSERT INTO users (name, number, password) VALUES (%s, %s, %s)",
            (name, number, hash_password(password))
        )
        db.commit()
        cursor.close(); db.close()

    except Exception as e:
        return render_template('login.html', tab='register', error=f"DB Error: {str(e)}")

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    session.update({'user': name, 'number': number, 'last_login': now})

    try: send_whatsapp_message(number, f"🎉 Hello {name}, Registration Successful!")
    except Exception as e: print("WhatsApp Error:", e)

    return redirect(url_for('dashboard'))

@app.route('/login', methods=['POST'])
def login():
    number   = request.form.get('number', '').strip()
    password = request.form.get('password', '')

    if not number or not password:
        return render_template('login.html', tab='login', error="Phone number and password required")

    try:
        db     = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE number = %s AND password = %s",
                       (number, hash_password(password)))
        user = cursor.fetchone()

        if not user:
            cursor.close(); db.close()
            return render_template('login.html', tab='login', error="Invalid number or password")

        # Update last_login
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute("UPDATE users SET last_login = %s WHERE id = %s", (now, user['id']))
        db.commit()
        cursor.close(); db.close()

    except Exception as e:
        return render_template('login.html', tab='login', error=f"DB Error: {str(e)}")

    session.update({'user': user['name'], 'number': number, 'last_login': now})

    try: send_whatsapp_message(number, "✅ Login Successful!")
    except Exception as e: print("WhatsApp Error:", e)

    return redirect(url_for('query_bp.query_page'))

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', name=session.get('user'),
                           number=session.get('number'), last_login=session.get('last_login'))

@app.route('/logout')
def logout(): session.clear(); return redirect('/')

@app.route('/download_pdf/<filename>')
def download_pdf(filename):
    pdf_path = os.path.join("static", filename)
    return send_file(pdf_path, as_attachment=True) if os.path.exists(pdf_path) else "No PDF available"

@app.route('/send_pdf')
def send_pdf():
    try:
        number = session.get('number')
        link   = f"{PUBLIC_URL}/download_pdf/{session.get('pdf_filename', 'output.pdf')}"
        send_whatsapp_message(number, f"📄 Download your PDF:\n{link}")
        return "✅ Sent on WhatsApp"
    except Exception as e: return str(e)

if __name__ == '__main__':
    init_users_table()   # Create users table on startup
    start_ngrok()
    app.run(debug=False, host="0.0.0.0", port=5000)

    