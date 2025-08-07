from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Route for index page
@app.route('/complaint_view')
def complaint_view():
    return render_template('complaint_view.html')

# Route for complaint form page
@app.route('/customer')
def complaint_form():
    return render_template('customer.html')

# Route for complaints page
@app.route('/complaints')
def complaints():
    return render_template('complaints.html')

# Route to handle form submission
@app.route('/submit-complaint', methods=['POST'])
def submit_complaint():
    name = request.form['name']
    email = request.form['email']
    complaint_type = request.form['complaint-type']
    details = request.form['details']

    complaint = {
        "name": name,
        "email": email,
        "complaintType": complaint_type,
        "details": details
    }

    # In a real application, save the complaint to a database
    # For this example, save to a JSON file or use a session

    # Here we are using a JSON file as an example
    import json
    try:
        with open('complaints.json', 'r') as file:
            complaints = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        complaints = []

    complaints.append(complaint)
    with open('complaints.json', 'w') as file:
        json.dump(complaints, file)

    return redirect(url_for('index'))

# Route to get complaints data (for displaying in complaints.html)
@app.route('/get-complaints', methods=['GET'])
def get_complaints():
    import json
    try:
        with open('complaints.json', 'r') as file:
            complaints = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        complaints = []

    return jsonify(complaints)

if __name__ == '__main__':
    app.run(debug=True)
