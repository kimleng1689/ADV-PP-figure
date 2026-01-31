from app import app
from flask import render_template
from figures import figures

figure_list = figures
@app.route('/')
def index():  # put application's code here
    return render_template('home.html', module='products', figures=figures)