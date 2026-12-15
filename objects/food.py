# class Food():
#     def __init__(self, food_name, price, description):
#         self.name = food_name
#         self.price = price
#         self.description = description
    
#     def display_info(self):
#         print(f"Name: {self.name}")
#         print(f"Price: €{self.price:.2f}")
#         print(f"Description: {self.description}")

foods = {
    "Bird Seeds": (5.00, "A staple food source made from a mixture of seeds."),
    "Millet": (4.50, "Small, easily digestible grain seeds often sold on a stalk."),
    "Sunflower Seeds": (4.00, "High-fat, protein-rich seeds that give birds a strong energy boost."),
    "Mixed Seeds": (4.75, "Blends combining grains like millet, oats, canary seed, and sunflower seeds for balanced nutrition across different bird species."),
    "Parrot Food": (8.00, "Specialized diets formulated for larger hookbills, usually combining larger seeds, nuts, dried fruits, grains, or extruded pellets."),
    "Egg Food": (8.50, "A soft, protein- and amino-acid-rich supplement made with baked egg and biscuits, commonly fed during breeding, moulting, or chick-rearing.") ,
    "Dried Fruits": (5.00, "Dehydrated pieces of fruits like papaya, pineapple, raisins, or berries used as sweet, vitamin-rich treats and foraging enrichment.") ,
    "Vitamin Supplements": (11.25, "Liquid drops or water-soluble powders that provide essential vitamins and minerals to support immunity, feather growth, and overall health.") ,
    "Cuttlebones": (3.50, "The natural internal shell of cuttlefish clipped to birdcages to supply bioavailable calcium for strong bones while helping trim beaks.") 
}

def display_foods():
    print("\nAvailable Foods:")
    for food_name, (price, description) in foods.items():
        print(f"{food_name} - {price:.2f}€")
    print()

def show_food_details():
    food_name = input("Enter the name of the food to see details: ").strip()
    if food_name in foods:
        price, description = foods[food_name]
        print(f"\nDetails for {food_name}:")
        print(f"Price: €{price:.2f}")
        print(f"Description: {description}")
    else:
        print(f"No details found for '{food_name}'. Please check the name and try again.")

def add_food():
    food_name = input("Enter the name of the food: ").title()
    if food_name in foods:
        print(f"{food_name} already exists in the list.")
        return
    try:
        price = float(input("Enter the price of the food: ").strip())
    except ValueError:
        print("Invalid price. Please enter a numeric value.")
        return
    description = input("Enter a description for the food: ").strip()
    foods[food_name] = (price, description)
    print(f"{food_name} has been added to the list.")

def remove_food():
    food_name = input("Enter the name of the food to remove: ").title()
    if food_name in foods:
        del foods[food_name]
        print(f"{food_name} has been removed from the list.")
    else:
        print(f"{food_name} not found in the list.")