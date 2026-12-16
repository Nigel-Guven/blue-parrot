class OrderItem:
    def __init__(self, name, price, category="", quantity=1):
        self.name = name
        self.price = float(price)
        self.category = category
        self.quantity = int(quantity)

    def line_subtotal(self):
        return self.price * self.quantity