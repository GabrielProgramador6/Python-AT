class Product:
    def __init__(self, id, name, quantity, price):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price

    def __init__(self, id, name, quantity, price, total_price):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.total_price = total_price

    def return_lista(self):
        return [self.id, self.name, self.quantity, self.price, (int(self.quantity) * float(self.price))]