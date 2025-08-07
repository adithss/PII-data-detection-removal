
from flask import Flask, request, render_template, redirect, url_for, flash
from flask_mail import Mail, Message
import random
import string
import psycopg2
from dotenv import load_dotenv
import os
from flask import Flask, request
from flask_bcrypt import Bcrypt

app = Flask(__name__)
bcrypt = Bcrypt(app)

# Load environment variables from .env file
load_dotenv('reset.env')

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY')  # Set your secret key for Flask session

# Flask-Mail configuration using environment variables
app.config['MAIL_SERVER'] = 'smtp.gmail.com'  # SMTP server address for Gmail
app.config['MAIL_PORT'] = 587  # SMTP port (typically 587 for TLS)
app.config['MAIL_USE_TLS'] = True  # Enable TLS encryption
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')  # Your email username
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')  # Your email password or app-specific password
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')  # Default sender email address

mail = Mail(app)

# Function to generate a random reset token
def generate_reset_token(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

# Function to connect to the PostgreSQL database
def get_db_connection():
    print("connection set aayi")
    return psycopg2.connect(
        dbname=os.getenv('DB_DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT')
    )

@app.route('/reset_password', methods=['GET', 'POST'])
def reset_password():
    conn = None
    try:
        print("funtion il keri")
        if request.method == 'POST':
            email = request.form['email']
            print("mail kiti",email)
            token = generate_reset_token()
            print("token kiti",token)
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute('UPDATE users SET reset_token = %s WHERE email = %s', (token, email))
            print("curset execute aayii")
            conn.commit()
            cur.close()
            conn.close()
            print("off ath kainj")
            msg = Message('Password Reset Request', recipients=[email])
            print("mesg set aki")
            msg.body = f'Your password reset code is {token}'
            print("mesg body set aki")

            mail.send(msg)
            print("mail set aayi")

            flash('A password reset code has been sent to your email.', 'info')
            return redirect('/verify_reset_token')  # Redirect back to the same endpoint

        # If method is GET, render the reset_password.html template
        return render_template('reset_password.html')

    except psycopg2.Error as e:
        print(f"Error: {e}")
        flash('An error occurred while processing your request.', 'danger')
        return redirect(url_for('reset_password'))  # Redirect back to the same endpoint

    finally:
        if conn:
            conn.close()

@app.route('/verify_reset_token', methods=['GET', 'POST'])
def verify_reset_token():
    if request.method == 'POST':
        email = request.form['email']
        token = request.form['token']
        new_password = request.form['new_password']
        hashed_password = bcrypt.generate_password_hash(new_password).decode('utf-8')
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT reset_token FROM users WHERE email = %s", (email,))
        stored_token = cur.fetchone()
        if stored_token and stored_token[0] == token:
            cur.execute("UPDATE users SET password = %s, reset_token = NULL WHERE email = %s", (hashed_password, email))
            conn.commit()
            flash('Your password has been reset.', 'success')
        else:
            flash('Invalid reset token.', 'danger')
        cur.close()
        conn.close()
        return redirect('http://localhost:3000')

    return render_template('verify_reset_token.html')

if __name__ == '__main__':
    app.run(debug=True)
