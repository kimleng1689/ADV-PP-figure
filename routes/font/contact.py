from app import app
from flask import render_template

@app.get('/contact')
def contact():
    return render_template('contact.html', module='contact')