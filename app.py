from flask import Flask, render_template, request, json
from figures import figures
from telegram import sendMessage
from tabulate import tabulate
from flask_mail import Mail, Message

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
db = SQLAlchemy(app)
migrate = Migrate(app, db)
import model

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'moontulip26@gmail.com'
app.config['MAIL_PASSWORD'] = 'dinc mmwf zlcq dzno'
app.config['MAIL_DEFAULT_SENDER'] = 'moontulip26@gmail.com'
mail = Mail(app)

import routes


if __name__ == '__main__':
    app.run()
