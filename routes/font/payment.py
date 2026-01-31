from app import app, mail, Message
from flask import render_template, request,json
from tabulate import tabulate

from telegram import sendMessage


@app.get('/payment')
def payment():
    return render_template('payment.html', module='payment')

@app.post('/place-order')
def placeOrder():
        form = request.form
        fullname = form.get('fullname')
        email = form.get('email')
        country = form.get('country')
        address = form.get('address')
        phone = form.get('phone')
        ordernotes = form.get('order-notes')
        cart_item_str = form.get('cart_item')
        cart_item = json.loads(cart_item_str)
        chat_id = '904574969'
# < !-- Tabulate -->
        table = []
        for item in cart_item:
            table.append([
                item["name"],
                f'${item["price"]}',
                f'{item["qty"]}',
                f'${int(item["price"]) * int(item["qty"])}'
            ])

        headers = ["Name", "Price", "Qty", "Total"]
        item = tabulate(table, headers=headers, tablefmt="plain")
# < !-- SendMessage -->
        html = (f"<strong>Customer Name: {fullname}</strong>\n"
                f"<strong>Country: {country}</strong>\n"
                f"<strong>Address: {address}</strong>\n"
                f"<strong>Email: {email}</strong>\n"
                f"<strong>Phone Number: {phone}</strong>\n"
                f"<i>-------------------------------</i>\n"
                f"<pre>{item}</pre>\n"
                )
        r = sendMessage(chat_id=chat_id, message=html)

# < !-- SendMail -->
        total = sum(int(item['price']) * int(item['qty']) for item in cart_item)
        exchange_rate = 4100
        total_khr = total * exchange_rate

        msg = Message('Here is the Invoice from Shop', recipients=['minnoonie5@gmail.com'])
        msg.body = 'This is a plain text email sent from Flask.'
        message = render_template('mail/invoice.html',
                                  client_name=fullname,
                                  client_email=email,
                                  client_address=address,
                                  items=cart_item,
                                  total=total,
                                  total_khr=total_khr)
        msg.html = message
        mail.send(msg)

        return f"Order placed: {r}"