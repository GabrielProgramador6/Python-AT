from model.Product import Product

def insert_items(item):
    items = []

    id, name, quantity, price = item

    total_price = float(price) * int(quantity)

    items.append(Product(id, name, quantity, price, total_price))

    return items