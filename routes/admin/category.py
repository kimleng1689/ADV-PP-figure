from app import app, db
from flask import render_template, request, redirect, url_for, flash
from model import Category

@app.route('/admin/category')
def admin_category_list():
    categories = Category.query.all()
    return render_template('admin/category/list.html', categories=categories)

@app.route('/admin/category/create', methods=['GET', 'POST'])
def admin_category_create():
    if request.method == 'POST':
        name = request.form.get('name')
        if not name:
            flash("Category name is required!", "danger")
            return redirect(url_for('admin_category_create'))
            
        new_category = Category(name=name)
        db.session.add(new_category)
        db.session.commit()
        flash(f'Category "{name}" created successfully!', 'success')
        return redirect(url_for('admin_category_list'))
    
    return render_template('admin/category/create.html')

@app.route('/admin/category/edit/<int:id>', methods=['GET', 'POST'])
def admin_category_edit(id):
    category = Category.query.get_or_404(id)
    if request.method == 'POST':
        name = request.form.get('name')
        if not name:
            flash("Category name is required!", "danger")
            return redirect(url_for('admin_category_edit', id=id))
            
        category.name = name
        db.session.commit()
        flash(f'Category "{category.name}" updated successfully!', 'info')
        return redirect(url_for('admin_category_list'))
    
    return render_template('admin/category/edit.html', category=category)

@app.route('/admin/category/delete/<int:id>')
def admin_category_delete(id):
    category = Category.query.get_or_404(id)
    name = category.name
    db.session.delete(category)
    db.session.commit()
    flash(f'Category "{name}" deleted successfully!', 'warning')
    return redirect(url_for('admin_category_list'))
