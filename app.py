from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
    
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    conn = sqlite3.connect('contacts.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contacts (name, email, message, date) VALUES (?, ?, ?, ?)",
        (name, email, message, date)
    )
    conn.commit()
    conn.close()

    return render_template('success.html', name=name)

@app.route('/contacts')
def view_contacts():
    conn = sqlite3.connect('contacts.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts")
    contacts = cursor.fetchall()
    conn.close()
    return render_template('contacts.html', contacts=contacts)
    
if __name__ == '__main__':
    app.run(debug=True)        
            
