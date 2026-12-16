class Food():
    def __init__(self, food_name, price, description):
        self.name = food_name
        self.price = price
        self.description = description
    
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: €{self.price:.2f}")
        print(f"Description: {self.description}")

