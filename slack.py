from flask import Flask, render_template, send_file, Response
import psycopg2
import os
from dotenv import load_dotenv
import io
from flask_cors import CORS
from flask import Flask, request, render_template, jsonify
from source_code_patterns import code_patterns_dictionary
import json
from pattern_source_code import select_languages
import json
import logging
import os

# Load environment variables
load_dotenv('db.env')


app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
CORS(app)

# Database configuration
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")

def get_file_data():
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            host='localhost'
        )
        cursor = conn.cursor()
        select_query = "SELECT id, file_name, file_type, is_sensitive, is_deleted FROM Files"
        cursor.execute(select_query)
        rows = cursor.fetchall()
        return rows
    except psycopg2.Error as e:
        print(f"Error fetching file data: {e}")
        return []
    finally:
        if conn:
            conn.close()
            
def process_file_data_for_preview(file_data, file_type):
    if file_type == 'application/pdf' or file_type.endswith('pdf'):
        # For PDF files, return a PDF viewer response
        return Response(file_data, mimetype='application/pdf')
    elif file_type.startswith('image/') or file_type.lower().endswith(('jpg', 'jpeg', 'png')):
        # For images, return an image response
        return Response(file_data, mimetype=file_type)
    elif file_type in ['application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'] or file_type.endswith(('document','docx')):
        # For Word documents, return a Word document response
        return render_template('placeholder.html')
    else:
        # Handle other file types as needed
        return "File preview not supported"

# @app.route('/')
# def index():
#     files = get_file_data()
#     return render_template('index.html', files=files)

@app.route('/files')
def display_files():
    files = get_file_data()
    return render_template('files.html', files=files)

@app.route('/')
def admin_portal():
    return render_template('admin_portal.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/control')
def control():
    return render_template('control.html')

@app.route('/feedback')
def feedback():
    return render_template('feedback.html')

@app.route('/firstpage')
def firstpage():
    return render_template('firstpage.html')

@app.route('/help')
def help():
    return render_template('help.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/slack_control')
def slack_control_display():
    return render_template('slack_control.html')

@app.route('/slack_analytics')
def slack_analytics():
    return render_template('slack_analytics.html')

@app.route('/message_logs')
def display_message_logs():
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password='dlab3114',
            host='localhost'

        )
        cursor = conn.cursor()
        select_query = "SELECT * FROM logged_messages"
        cursor.execute(select_query)
        rows = cursor.fetchall()

        # Assuming you have a template called 'message_logs.html' to display the data
        return render_template('message_logs.html', logs=rows)

    except psycopg2.Error as e:
        print(f"Error fetching message logs: {e}")
        return "Error fetching message logs", 500
    finally:
        if conn:
            conn.close()
            
@app.route('/visuals')
def visualize_message_logs():
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            host='localhost'
        )
        cursor = conn.cursor()
        select_query = "SELECT * FROM logged_messages"
        cursor.execute(select_query)
        rows = cursor.fetchall()

        # Pass data to the dashboard template
        return render_template('dashboard.html', logs=rows)

    except psycopg2.Error as e:
        print(f"Error fetching message logs: {e}")
        return "Error fetching message logs", 500
    finally:
        if conn:
            conn.close()

@app.route('/preview/<int:file_id>')
def preview_file(file_id):
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            host='localhost'
        )
        cursor = conn.cursor()
        select_query = "SELECT file_data, file_type FROM Files WHERE id = %s"
        cursor.execute(select_query, (file_id,))
        file_data, file_type = cursor.fetchone()

        # Assuming you have a function to process the file_data for preview
        preview_content = process_file_data_for_preview(file_data, file_type)

        # Return a response for previewing
        return preview_content

    except psycopg2.Error as e:
        print(f"Error previewing file: {e}")
        return "Error previewing file", 500
    finally:
        if conn:
            conn.close()

@app.route('/download/<int:file_id>')
def download_file(file_id):
    conn = None
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            host='localhost'
        )
        cursor = conn.cursor()
        select_query = "SELECT file_data, file_type, file_name FROM Files WHERE id = %s"
        cursor.execute(select_query, (file_id,))
        file_data, file_type, file_name = cursor.fetchone()

        # Send the file as an attachment for download
        return send_file(io.BytesIO(file_data), mimetype=file_type, as_attachment=True, download_name=f"{file_name.split('.')[0]}_file_id-{file_id}.{file_type.split('/')[-1]}")

    except psycopg2.Error as e:
        print(f"Error downloading file: {e}")
        return "Error downloading file", 500
    finally:
        if conn:
            conn.close()
            
# Check Box Integration

# Function to update patterns in dynamic_patterns.py
def update_patterns_file(patterns):
    try:
        with open('patterns_code.py', 'w') as f:
            f.write(f"patterns_to_check = {patterns}\n")
        logger.info("Updated patterns_code.py with new patterns.")
        global patterns_to_check
        patterns_to_check = patterns
        logger.info("Updated global patterns_to_check variable.")
    except Exception as e:
        logger.error(f"Failed to update patterns_code.py: {e}")
        return None
    
# Route for the Slack control page
@app.route('/checkbox', methods=['GET', 'POST'])
def slack_control():
    global patterns_to_check
    if request.method == 'POST':
        try:
            # Get selected languages from the form
            selected_languages = request.form.getlist('selectedLanguages')
            if not selected_languages:
                selected_languages = list(code_patterns_dictionary.keys())
                app.logger.info("Default selection: All languages are selected")
            else:
                selected_languages = json.loads(selected_languages[0])
                app.logger.info(f"Custom selection: {selected_languages}")

            # Now selected_patterns contains the patterns for the selected languages
            patterns =select_languages (selected_languages)
            app.logger.info("Selected Patterns to iterate through:")
            app.logger.info(patterns)

            update_patterns_file(patterns)
            # Render a template or return a response as needed
            return render_template('checkbox.html')

        except Exception as e:
            logger.error(f"Error processing selection : {e}")
            return jsonify({'error': 'Failed to process selection'}), 500
    
    # Render the initial Slack control page template for GET requests
    return render_template('checkbox.html')

if __name__ == '__main__':
    app.run(debug=True)

