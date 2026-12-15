class Food():
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description

foods = [
    Food(
        "Bird Seeds", 5.00, "A staple food source made from a mixture of seeds that are suitable for feeding birds."
    ),
    Food(
        "Millet", 4.50, "Small, easily digestible grain seeds often sold on a stalk"
    ),
    Food(
        "Sunflower Seeds",
        4.00,
        "High-fat, protein-rich seeds that give birds a strong energy boost.",
    ),
]