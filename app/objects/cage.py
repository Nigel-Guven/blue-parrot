class Cage:
    def __init__(self, cage_type, material, size, price):
        self.cage_type = cage_type
        self.material = material
        self.size = size
        self.price = price

    def display_info(self):
        print(f"Type: {self.cage_type}")
        print(f"Material: {self.material}")
        print(f"Size: {self.size}")
        print(f"Price: €{self.price:.2f}")