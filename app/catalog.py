from pathlib import Path

from app.order import add_to_order
from app.utils.csv_reader import read_csv


DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_product_categories():
    """Load products from each category's CSV file."""
    category_specs = [
        ("Birds", "birds.csv", "species"),
        ("Food", "foods.csv", "food_name"),
        ("Cages", "cages.csv", "cage_type"),
        ("Grooming Supplies", "grooming_supplies.csv", "name"),
        ("Breeding Supplies", "breeding_supplies.csv", "name"),
        ("First Aid", "firstaid.csv", "name"),
        ("Animals", "animals.csv", "species"),
    ]
    return [
        {
            "name": name,
            "name_field": name_field,
            "products": read_csv(DATA_DIR / filename),
        }
        for name, filename, name_field in category_specs
    ]


def _choose_product_number(prompt, maximum):
    try:
        choice = int(input(prompt).strip())
    except ValueError:
        print("Please enter a number from the list.")
        return None

    if not 1 <= choice <= maximum:
        print("Please choose a number from the list.")
        return None
    return choice - 1


def _display_product_details(product, name_field):
    print("\nProduct Details")
    print("-" * 32)
    print(product[name_field])
    for field, value in product.items():
        if field not in {name_field, "price"}:
            print(f"{field.replace('_', ' ').title()}: {value}")
    print(f"Price: €{float(product['price']):.2f}")


def browse_products(categories, order):
    """Let the customer browse a category, see details, and add an item."""
    print("\nProduct Categories")
    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category['name']}")
    print("0. Return to the main menu")

    category_choice = input("Choose a category: ").strip()
    if category_choice == "0":
        return
    try:
        category_index = int(category_choice) - 1
    except ValueError:
        print("Please enter a number from the list.")
        return
    if not 0 <= category_index < len(categories):
        print("Please choose a number from the list.")
        return

    category = categories[category_index]
    products = category["products"]
    if not products:
        print(f"There are no {category['name'].lower()} available.")
        return

    name_field = category["name_field"]
    print(f"\n{category['name']}")
    for number, product in enumerate(products, start=1):
        print(f"{number}. {product[name_field]} — €{float(product['price']):.2f}")

    product_index = _choose_product_number("Choose a product to view: ", len(products))
    if product_index is None:
        return

    product = products[product_index]
    _display_product_details(product, name_field)
    add_choice = input("Add this product to your order? (y/n): ").strip().lower()
    if add_choice == "y":
        add_to_order(
            order,
            product[name_field],
            product["price"],
            category["name"],
        )
        print(f"Added {product[name_field]} to your order.")
    else:
        print("Product was not added to your order.")
