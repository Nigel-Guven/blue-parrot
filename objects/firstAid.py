class FirstAid():
    def __init__(self, name, price, description, healing_amount):
        self.name = name
        self.price = price
        self.description = description

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: €{self.price:.2f}")
        print(f"Description: {self.description}")
        