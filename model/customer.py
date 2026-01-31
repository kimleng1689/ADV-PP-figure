from app import db

class Customer(db.Model):
    id: object = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(200), nullable=False)
    remark = db.Column(db.String(200))