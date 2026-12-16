from animals import add_animal, display_animal_age, display_animal_price, display_animals
from app.banner import display_banner
from app.csv_reader import read_csv
from app.order import add_to_order, complete_purchase, review_order


animal_products = read_csv("data/animals.csv")
birds = read_csv("data/birds.csv")
cages = read_csv("data/cages.csv")
firstaid = read_csv("data/firstaid.csv")
foods = read_csv("data/foods.csv")
breeding_supplies = read_csv("data/breeding_supplies.csv")
grooming_supplies = read_csv("data/grooming_supplies.csv")


def display_product_list(title, products, name_key):
    print(f"\nAvailable {title}:")
    for product in products:
        print(f"{product[name_key]}: €{float(product['price']):.2f}")


def add_product_to_order(order, categories):
    print("\nChoose a product category:")
    for number, (category, _, _) in enumerate(categories, start=1):
        print(f"{number}. {category}")

    try:
        category_choice = int(input("Choose a category: ").strip())
        category, products, name_key = categories[category_choice - 1]
    except (ValueError, IndexError):
        print("Please choose a valid category number.")
        return

    if not products:
        print(f"There are no {category.lower()} available.")
        return

    print(f"\nAvailable {category.lower()}:")
    for number, product in enumerate(products, start=1):
        print(
            f"{number}. {product[name_key]}: "
            f"€{float(product['price']):.2f}"
        )

    try:
        product_choice = int(input("Choose a product: ").strip())
        product = products[product_choice - 1]
    except (ValueError, IndexError):
        print("Please choose a valid product number.")
        return

    product_name = product[name_key]
    add_to_order(order, product_name, product["price"])
    print(f"Added {product_name} to your order.")


def main():
    print("\tWelcome to the Blue Parrot Pet Shop!")
    display_banner()

    order = []
    categories = [
        ("Birds", birds, "species"),
        ("Animals", animal_products, "name"),
        ("Cages", cages, "cage_type"),
        ("Food", foods, "food_name"),
        ("First aid", firstaid, "name"),
        ("Breeding supplies", breeding_supplies, "name"),
        ("Grooming supplies", grooming_supplies, "name"),
    ]

    while True:
        print("\nPet Shop Menu")
        print("1. List birds and prices")
        print("2. List animals and prices")
        print("3. Add an animal to the catalog")
        print("4. Show an animal's age")
        print("5. Show an animal's price")
        print("6. List foods and prices")
        print("7. List first aid items and prices")
        print("8. List cages and prices")
        print("9. List breeding supplies and prices")
        print("10. List grooming supplies and prices")
        print("11. Add a product to your order")
        print("12. Review your current order")
        print("13. Complete your purchase")
        print("14. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            display_product_list("Birds", birds, "species")
        elif choice == "2":
            display_animals()
        elif choice == "3":
            add_animal()
            categories[1] = ("Animals", read_csv("data/animals.csv"), "name")
        elif choice == "4":
            display_animal_age()
        elif choice == "5":
            display_animal_price()
        elif choice == "6":
            display_product_list("Foods", foods, "food_name")
        elif choice == "7":
            display_product_list("First Aid Items", firstaid, "name")
        elif choice == "8":
            display_product_list("Cages", cages, "cage_type")
        elif choice == "9":
            display_product_list("Breeding Supplies", breeding_supplies, "name")
        elif choice == "10":
            display_product_list("Grooming Supplies", grooming_supplies, "name")
        elif choice == "11":
            add_product_to_order(order, categories)
            if order:
                review_order(order)
        elif choice == "12":
            review_order(order)
        elif choice == "13":
            complete_purchase(order)
        elif choice == "14":
            print("Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 14.")


if __name__ == "__main__":
    main()
