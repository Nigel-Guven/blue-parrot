from app.banner import display_banner
from app.catalog import browse_products, load_product_categories
from app.order import complete_purchase, review_order


def main():
    print("\tWelcome to the Blue Parrot Pet Shop!")
    display_banner()

    categories = load_product_categories()
    order = []

    while True:
        print("\nPet Shop")
        print("1. Browse product categories")
        print("2. Review current order")
        print("3. Complete purchase")
        print("4. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            browse_products(categories, order)
        elif choice == "2":
            review_order(order)
        elif choice == "3":
            complete_purchase(order)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 4.")


if __name__ == "__main__":
    main()
