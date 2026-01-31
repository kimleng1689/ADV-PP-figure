from app import app , db
from flask import request, render_template


@app.get('/admin/layout')
def layout():
    return render_template('admin/layout.html')

