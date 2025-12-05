import os
import sqlite3
from flask import Flask, g, render_template, request, redirect, url_for, session, flash

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE = os.environ.get('APP_DB', os.path.join(BASE_DIR, 'users.db'))
SECRET_KEY = os.environ.get('APP_SECRET', 'change_this_secret_for_prod')

app = Flask(__name__)
app.config.update(SECRET_KEY=SECRET_KEY)


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db


@app.teardown_appcontext
def close_db(exc):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


def init_db():
    if os.path.exists(DATABASE):
        print(f"Database '{DATABASE}' already exists. Remove it to reinitialize.")
        return
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            flag TEXT
        )
    ''')
    cur.execute('INSERT INTO users (username, password, flag) VALUES (?, ?, ?)',
                ('admin', 'password', 'CTF{example_flag}'))
    conn.commit()
    conn.close()
    print('Initialized database with one sample user (admin/password).')


@app.route('/')
def index():
    # show login page
    return render_template('index.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '').strip()
    if not username or not password:
        flash('اسم المستخدم او كلمة السر ناقص')
        return redirect(url_for('index'))
    db = get_db()
    cur = db.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
    user = cur.fetchone()
    if user:
        session['user'] = user['username']
        return redirect(url_for('flag'))
    else:
        flash('اسم المستخدم او كلمة السر خطأ')
        return redirect(url_for('index'))


@app.route('/flag')
def flag():
    if 'user' not in session:
        return redirect(url_for('index'))
    db = get_db()
    cur = db.execute('SELECT flag FROM users WHERE username=?', (session['user'],))
    row = cur.fetchone()
    return render_template('flag.html', flag=(row['flag'] if row and row['flag'] else 'no-flag'))


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    import sys
    if 'initdb' in sys.argv:
        init_db()
        sys.exit(0)
    # run dev server
    app.run(host='0.0.0.0', port=5000, debug=True)