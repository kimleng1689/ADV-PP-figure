from app import app
from flask import render_template
from figures import figures

figure_list = figures

@app.get('/products')
def product():
    return render_template('products.html', module='products', figures=figures)