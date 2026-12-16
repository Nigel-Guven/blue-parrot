class Supplies():
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description

    # Display product information
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: €{self.price:.2f}")
        print(f"Description: {self.description}")



breeding_supplies = [
    Supplies("Breeding Boxes", 25.00, "Boxes for birds to lay eggs and nest."),
    Supplies("Nesting Materials", 8.00, "Coconut fibre, hay and straw for nesting."),
    Supplies("Egg Incubators", 75.00, "Equipment to help incubate eggs."),
    Supplies("Artificial Eggs", 5.00, "Fake eggs used for breeding purposes."),
    Supplies("Egg Food", 10.00, "Nutritional food for breeding birds."),
    Supplies("Baby Bird Formula", 15.00, "Formula for feeding baby birds."),
    Supplies("Hand-Feeding Syringes", 4.00, "Syringes for feeding baby birds."),
    Supplies("Feeding Spoons", 3.00, "Small spoons for hand-feeding."),
    Supplies("Nesting Bowls", 7.00, "Bowls for birds to build their nests."),
    Supplies("Calcium Supplements", 9.00, "Calcium support for healthy eggs.")
]