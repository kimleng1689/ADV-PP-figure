from app import app, db
from flask import render_template, request, redirect, url_for, flash
from model import Branch

@app.route('/admin/branch')
def admin_branch_list():
    branches = Branch.query.all()
    return render_template('admin/branch/list.html', branches=branches)

@app.route('/admin/branch/create', methods=['GET', 'POST'])
def admin_branch_create():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        address = request.form.get('address')
        description = request.form.get('description')
        
        new_branch = Branch(name=name, phone=phone, address=address, description=description)
        db.session.add(new_branch)
        db.session.commit()
        flash(f'Branch "{name}" created successfully!', 'success')
        return redirect(url_for('admin_branch_list'))
    
    return render_template('admin/branch/create.html')

@app.route('/admin/branch/edit/<int:id>', methods=['GET', 'POST'])
def admin_branch_edit(id):
    branch = Branch.query.get_or_404(id)
    if request.method == 'POST':
        branch.name = request.form.get('name')
        branch.phone = request.form.get('phone')
        branch.address = request.form.get('address')
        branch.description = request.form.get('description')
        
        db.session.commit()
        flash(f'Branch "{branch.name}" updated successfully!', 'info')
        return redirect(url_for('admin_branch_list'))
    
    return render_template('admin/branch/edit.html', branch=branch)

@app.route('/admin/branch/delete/<int:id>')
def admin_branch_delete(id):
    branch = Branch.query.get_or_404(id)
    name = branch.name
    db.session.delete(branch)
    db.session.commit()
    flash(f'Branch "{name}" deleted successfully!', 'warning')
    return redirect(url_for('admin_branch_list'))
