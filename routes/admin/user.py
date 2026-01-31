from app import app, db
from flask import render_template, request, redirect, url_for, flash
from model import User

@app.route('/admin/user')
def admin_user_list():
    users = User.query.all()
    return render_template('admin/user/list.html', users=users)

@app.route('/admin/user/create', methods=['GET', 'POST'])
def admin_user_create():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        remark = request.form.get('remark')
        
        new_user = User(
            username=username,
            email=email,
            password=password,
            remark=remark
        )
        db.session.add(new_user)
        db.session.commit()
        flash(f'User "{username}" created successfully!', 'success')
        return redirect(url_for('admin_user_list'))
    
    return render_template('admin/user/create.html')

@app.route('/admin/user/edit/<int:id>', methods=['GET', 'POST'])
def admin_user_edit(id):
    user = User.query.get_or_404(id)
    if request.method == 'POST':
        user.username = request.form.get('username')
        user.email = request.form.get('email')
        if request.form.get('password'):
            user.password = request.form.get('password')
        user.remark = request.form.get('remark')
        
        db.session.commit()
        flash(f'User "{user.username}" updated successfully!', 'info')
        return redirect(url_for('admin_user_list'))
    
    return render_template('admin/user/edit.html', user=user)

@app.route('/admin/user/confirm_delete/<int:id>')
def admin_user_confirm_delete(id):
    user = User.query.get_or_404(id)
    return render_template('admin/user/confirm_delete.html', user=user)

@app.route('/admin/user/delete/<int:id>', methods=['POST'])
def admin_user_delete(id):
    user = User.query.get_or_404(id)
    name = user.username
    db.session.delete(user)
    db.session.commit()
    flash(f'User "{name}" deleted successfully!', 'warning')
    return redirect(url_for('admin_user_list'))
