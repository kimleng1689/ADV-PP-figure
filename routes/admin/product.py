import os
from app import app, db
from flask import render_template, request, redirect, url_for, flash
from model import Product, Category
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'static/SkullPanda'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/admin/product')
def admin_product_list():
    products = Product.query.all()
    return render_template('admin/product/list.html', products=products)

@app.route('/admin/product/create', methods=['GET', 'POST'])
def admin_product_create():
    if request.method == 'POST':
        name = request.form.get('name')
        category_id = request.form.get('category_id')
        cost = request.form.get('cost')
        price = request.form.get('price')
        stock = request.form.get('stock')
        description = request.form.get('description')
        
        # Handle File Upload
        file = request.files.get('image')
        filename = None
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.root_path, app.config['UPLOAD_FOLDER'], filename))
        else:
            filename = request.form.get('image_url') # fallback to manual name if provided
        
        new_product = Product(
            name=name, 
            category_id=category_id, 
            cost=cost, 
            price=price, 
            stock=stock, 
            description=description,
            image=filename
        )
        db.session.add(new_product)
        db.session.commit()
        flash(f'Product "{name}" added successfully!', 'success')
        return redirect(url_for('admin_product_list'))
    
    categories = Category.query.all()
    return render_template('admin/product/create.html', categories=categories)

@app.route('/admin/product/edit/<int:id>', methods=['GET', 'POST'])
def admin_product_edit(id):
    product = Product.query.get_or_404(id)
    if request.method == 'POST':
        product.name = request.form.get('name')
        product.category_id = request.form.get('category_id')
        product.cost = request.form.get('cost')
        product.price = request.form.get('price')
        product.stock = request.form.get('stock')
        product.description = request.form.get('description')
        
        # Handle File Upload
        file = request.files.get('image')
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.root_path, app.config['UPLOAD_FOLDER'], filename))
            product.image = filename
        elif request.form.get('image_url'):
            product.image = request.form.get('image_url')
        
        db.session.commit()
        flash(f'Product "{product.name}" updated successfully!', 'info')
        return redirect(url_for('admin_product_list'))
    
    categories = Category.query.all()
    return render_template('admin/product/edit.html', product=product, categories=categories)

@app.route('/admin/product/delete/<int:id>')
def admin_product_delete(id):
    product = Product.query.get_or_404(id)
    name = product.name
    db.session.delete(product)
    db.session.commit()
    flash(f'Product "{name}" deleted successfully!', 'warning')
    return redirect(url_for('admin_product_list'))
