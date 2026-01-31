from app import app
from flask import render_template

@app.get('/cart')
def cart():
    return render_template('cart.html', module='cart')