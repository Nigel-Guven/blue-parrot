class FirstAid():
    def __init__(self, name, price, description):
        self.name = name
        self.price = price
        self.description = description

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Price: €{self.price:.2f}")
        print(f"Description: {self.description}")
'''
FirstAid_items = {
    "Bird Vitamins": (10.50, "Liquid drops, powders, or water additives supplying essential vitamins to support immunity, plumage, and recovery during stress or illness."),
    "Calcium Supplements": (12.00, "Liquid calcium solutions, balancers, or powders used to support bone strength, eggshell quality, and nerve and muscle function."),
    "Mineral Supplements": (9.50, "Mineral blends, blocks, or grits providing trace minerals to aid digestion and overall metabolic health."),
    "First Aid Supplies": (18.00, "Emergency care essentials—such as bleeding stoppers, gauze, wraps, and saline—for managing minor wounds or broken blood feathers."),
    "Bird Scales": (35.00, "Precision gram scales with a perch or weighing platform for monitoring a bird's weight over time.")
}

def display_firstaid_items():
    print("\nAvailable First Aid Items:")
    for item_name, (price, description) in FirstAid_items.items():
        print(f"{item_name} - €{price:.2f}")
    print()

def show_firstaid_details():
    item_name = input("Enter the name of the first aid item to see details: ").strip()
    if item_name in FirstAid_items:
        price, description = FirstAid_items[item_name]
        print(f"\nDetails for {item_name}:")
        print(f"Price: €{price:.2f}")
        print(f"Description: {description}")
    else:
        print(f"No details found for '{item_name}'. Please check the name and try again.")

def add_firstaid_item():
    item_name = input("Enter the name of the first aid item: ").title()
    if item_name in FirstAid_items:
        print(f"{item_name} already exists in the list.")
        return
    try:
        price = float(input("Enter the price of the first aid item: ").strip())
    except ValueError:
        print("Invalid price. Please enter a numeric value.")
        return
    description = input("Enter a description for the first aid item: ").strip()
    FirstAid_items[item_name] = (price, description)
    print(f"{item_name} has been added to the list.")

def remove_firstaid_item():
    item_name = input("Enter the name of the first aid item to remove: ").title()
    if item_name in FirstAid_items:
        del FirstAid_items[item_name]
        print(f"{item_name} has been removed")
    else:
        print(f"{item_name} not found")
        '''