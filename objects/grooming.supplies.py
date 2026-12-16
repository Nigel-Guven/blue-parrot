class Supplies():
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: €{self.price:.2f}")
        print(f"Description: {self.description}")


# Store grooming supplies
grooming_supplies = [
    Supplies("Bird Nail Clippers", 8.00, "Clippers for trimming bird nails."),
    Supplies("Bird Beak Care Products", 12.00, "Products for maintaining beak health."),
    Supplies("Feather Conditioning Spray", 10.00, "Spray to keep feathers in good condition."),
    Supplies("Bird Bath Containers", 15.00, "Containers for birds to bathe in."),
    Supplies("Bird Shampoo", 9.00, "Shampoo designed for birds."),
    Supplies("Grooming Brushes", 6.00, "Brushes for feather care."),
    Supplies("Bird-Safe Cleaning Wipes", 5.00, "Wipes for cleaning birds safely."),
    Supplies("Perches for Nail Trimming", 12.00, "Perches that help maintain nail length."),
    Supplies("Feather Care Spray", 11.00, "Spray for feather maintenance."),
    Supplies("Bird Bath Sprays", 7.00, "Sprays to encourage bathing.")
]
