import os

from flask import Flask
from flask_mail import Mail
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    "mysql+pymysql://admin:Sela.8899@database-1.cn40igkiipup.eu-north-1.rds.amazonaws.com:3306/dbsu413",
    "sqlite:///app.db"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)
migrate = Migrate(app, db)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'moontulip26@gmail.com'
app.config['MAIL_PASSWORD'] = 'dinc mmwf zlcq dzno'
app.config['MAIL_DEFAULT_SENDER'] = 'moontulip26@gmail.com'
mail = Mail(app)




if __name__ == '__main__':
    app.run()
