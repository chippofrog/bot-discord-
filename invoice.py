import random
import datetime

def generate_invoice(product, duration, price):
    invoice_id = f"INV-{random.randint(10000,99999)}"
    date = datetime.datetime.now().strftime("%d-%m-%Y")

    return {
        "id": invoice_id,
        "product": product,
        "duration": duration,
        "price": price,
        "date": date
    }