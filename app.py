from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import mysql.connector
from mysql.connector import Error
import hashlib
import os

app = Flask(__name__)
app.secret_key = 'quiz_secret_key_2024'

# ── Database Configuration ──────────────────────────────────────────────────
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Sathyavidhya@19',        # ← Change to your MySQL password
    'database': 'quiz_db'
}

def get_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"DB Error: {e}")
        return None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ── Home ─────────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('home.html')

# ── Register ─────────────────────────────────────────────────────────────────
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email    = request.form['email']
        password = hash_password(request.form['password'])

        db = get_db()
        if db:
            cursor = db.cursor()
            try:
                cursor.execute(
                    "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                    (username, email, password)
                )
                db.commit()
                cursor.close()
                db.close()
                return redirect(url_for('login'))
            except Exception as e:
                print("REGISTER ERROR:", e)   # ← shows error in terminal
                return render_template('register.html', error=str(e))
        else:
            print("DB CONNECTION successfull")
            return render_template('register.html', error="Database connection failed.")
    return render_template('register.html')
# ── Login ─────────────────────────────────────────────────────────────────────
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email    = request.form['email']
        password = hash_password(request.form['password'])

        db = get_db()
        if db:
            cursor = db.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM users WHERE email=%s AND password=%s",
                (email, password)
            )
            user = cursor.fetchone()
            cursor.close(); db.close()

            if user:
                session['user_id']  = user['id']
                session['username'] = user['username']
                session['is_admin'] = user['is_admin']
                return redirect(url_for('admin') if user['is_admin'] else url_for('quiz'))
            else:
                return render_template('login.html', error="Invalid email or password.")
    return render_template('login.html')

# ── Logout ───────────────────────────────────────────────────────────────────
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

# ── Quiz ──────────────────────────────────────────────────────────────────────
@app.route('/quiz')
def quiz():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('quiz.html', username=session['username'])

@app.route('/api/questions')
def get_questions():
    db = get_db()
    if db:
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT id, question_text, option_a, option_b, option_c, option_d FROM questions")
        questions = cursor.fetchall()
        cursor.close(); db.close()
        return jsonify(questions)
    return jsonify([])

@app.route('/api/submit', methods=['POST'])
def submit_quiz():
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401

    data    = request.json
    answers = data.get('answers', {})

    db = get_db()
    if not db:
        return jsonify({'score': 0})

    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT id, correct_answer FROM questions")
    questions = cursor.fetchall()

    score = sum(
        1 for q in questions
        if str(q['id']) in answers and
           answers[str(q['id'])].upper() == q['correct_answer'].upper()
    )
    total = len(questions)

    # Store result
    cursor.execute(
        "INSERT INTO results (user_id, score, total) VALUES (%s, %s, %s)",
        (session['user_id'], score, total)
    )
    db.commit()
    cursor.close(); db.close()

    return jsonify({'score': score, 'total': total})

# ── Result ────────────────────────────────────────────────────────────────────
@app.route('/result')
def result():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('result.html', username=session['username'])

# ── Admin ─────────────────────────────────────────────────────────────────────
@app.route('/admin')
def admin():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    db = get_db()
    questions = []
    if db:
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM questions")
        questions = cursor.fetchall()
        cursor.close(); db.close()
    return render_template('admin.html', questions=questions)

@app.route('/admin/add', methods=['POST'])
def add_question():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    db = get_db()
    if db:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_answer) VALUES (%s,%s,%s,%s,%s,%s)",
            (request.form['question_text'], request.form['option_a'],
             request.form['option_b'],      request.form['option_c'],
             request.form['option_d'],      request.form['correct_answer'])
        )
        db.commit(); cursor.close(); db.close()
    return redirect(url_for('admin'))

@app.route('/admin/delete/<int:qid>')
def delete_question(qid):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    db = get_db()
    if db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM questions WHERE id=%s", (qid,))
        db.commit(); cursor.close(); db.close()
    return redirect(url_for('admin'))

@app.route('/admin/edit/<int:qid>', methods=['GET', 'POST'])
def edit_question(qid):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    db = get_db()
    if request.method == 'POST' and db:
        cursor = db.cursor()
        cursor.execute(
            "UPDATE questions SET question_text=%s, option_a=%s, option_b=%s, option_c=%s, option_d=%s, correct_answer=%s WHERE id=%s",
            (request.form['question_text'], request.form['option_a'],
             request.form['option_b'],      request.form['option_c'],
             request.form['option_d'],      request.form['correct_answer'], qid)
        )
        db.commit(); cursor.close(); db.close()
        return redirect(url_for('admin'))
    question = None
    if db:
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM questions WHERE id=%s", (qid,))
        question = cursor.fetchone()
        cursor.close(); db.close()
    return render_template('edit_question.html', question=question)

if __name__ == '__main__':
    app.run(debug=True)
