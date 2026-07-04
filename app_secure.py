from flask import Flask, request, render_template_string
import sqlite3
from encryption import encrypt_data, decrypt_data

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY, username TEXT, password TEXT)''')
    c.execute("INSERT OR IGNORE INTO users VALUES (1, 'admin', 'admin123')")
    c.execute("INSERT OR IGNORE INTO users VALUES (2, 'humaira', 'pass456')")
    conn.commit()
    conn.close()

HTML = '''
<h2>Secure Login Page</h2>
<form method="POST">
    Username: <input name="username"><br><br>
    Password: <input name="password" type="password"><br><br>
    <input type="submit" value="Login">
</form>
<p>{{ message }}</p>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        # SAFE query - parameterized, no string concatenation
        query = "SELECT * FROM users WHERE username=? AND password=?"
        c.execute(query, (username, password))
        user = c.fetchone()
        conn.close()

        if user:
            message = f'✅ Login Successful! Welcome {user[1]}'
        else:
            message = '❌ Invalid credentials'

    return render_template_string(HTML, message=message)

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5001)