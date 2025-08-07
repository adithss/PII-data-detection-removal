from flask import Flask, request, redirect, session, url_for
import msal
import os
from dotenv import load_dotenv

# Load environment variables from ms.env
load_dotenv(dotenv_path='ms.env')

app = Flask(__name__)
app.secret_key = os.urandom(24)  # Used to keep the client-side sessions secure

# Set your Microsoft Identity variables from environment variables
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
AUTHORITY = os.getenv('AUTHORITY')
REDIRECT_PATH = os.getenv('REDIRECT_PATH')
SCOPE = os.getenv('SCOPE').split() if os.getenv('SCOPE') else ['User.Read']

msal_app = msal.ConfidentialClientApplication(
    CLIENT_ID,
    authority=AUTHORITY,
    client_credential=CLIENT_SECRET,
    token_cache=None
)

# Convert SCOPE to list if it's not already a list, tuple, or set
if SCOPE:
    if not isinstance(SCOPE, (list, tuple, set)):
        SCOPE = [SCOPE]  # Assuming SCOPE is a single scope string
else:
    SCOPE = []  # Default to an empty list if SCOPE is not set

app.config['SECRET_KEY'] = 'super-secret-key'
# Example route for rendering the login page
@app.route('/')
def index():
     return render_template('admin_portal.html')

@app.route('/login')
def login():
    login_url = msal_app.get_authorization_request_url(
        scopes=SCOPE,
        redirect_uri=url_for('authorized', _external=True)
    )
    return redirect(login_url)

@app.route(REDIRECT_PATH)
def authorized():
    if request.args.get('code'):
        result = msal_app.acquire_token_by_authorization_code(
            request.args['code'],
            scopes=SCOPE,
            redirect_uri=url_for('authorized', _external=True)
        )

        if 'error' in result:
            return f"Error: {result['error']}"

        session['user'] = {
            'name': result.get('id_token_claims').get('name', 'Unknown'),
            'email': result.get('id_token_claims').get('preferred_username', 'Unknown')
        }

        return redirect(url_for('profile'))

    return 'Login failed'

@app.route('/profile')
def profile():
    user = session.get('user')
    if user:
        return redirect('http://127.0.0.1:5000/')
    else:
        return 'User not authenticated'


if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5001)
