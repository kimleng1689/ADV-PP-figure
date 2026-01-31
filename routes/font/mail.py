from app import app, mail, Message
from flask import render_template

@app.route('/sendMail')
def send_email():
    msg = Message('Here is the Invoice from Shop', recipients=['minnoonie5@gmail.com'])
    msg.body = 'This is a plain text email sent from Flask.'
    message = render_template('mail/invoice.html')
    msg.html = message
    mail.send(msg)
    return 'Email sent succesfully!'