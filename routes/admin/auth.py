from app import app, db
from flask import render_template, request, redirect, url_for, flash, session
from model import User

@app.get('/admin/login')
def admin_login():
    return render_template('admin/login.html')


@app.post('/admin/do_login')
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')

    # Simple plain text password check as per existing user implementation
    user = User.query.filter_by(username=username).first()

    if user and user.password == password:
        session['admin_logged_in'] = True
        session['admin_user_id'] = user.id
        session['admin_username'] = user.username
        flash('Login successful!', 'success')
        return redirect(url_for('layout'))  # Redirect to admin dashboard
    else:
        flash('Invalid username or password', 'danger')
        return redirect(url_for('admin_login'))

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    session.pop('admin_user_id', None)
    session.pop('admin_username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin_login'))
