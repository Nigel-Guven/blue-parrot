from app.catalog import load_product_categories
from app.handlers.animal_handler import AnimalHandler
from app.handlers.bird_handler import BirdHandler
from app.handlers.breeding_supplies_handler import BreedingSuppliesHandler
from app.handlers.cage_handler import CageHandler
from app.handlers.first_aid_handler import FirstAidHandler
from app.handlers.food_handler import FoodHandler
from app.handlers.grooming_supplies_handler import GroomingSuppliesHandler
from app.handlers.order_handler import OrderHandler
from app.interface.banner import display_banner
from app.interface.menu import get_menu_choice
from app.objects.employee import employee_access
from app.objects.order import Order


def main() -> None:
    display_banner()

    categories = load_product_categories()
    order = Order()

    animal_handler = AnimalHandler()
    bird_handler = BirdHandler()
    breeding_bird_handler = BreedingSuppliesHandler()
    cage_handler = CageHandler()
    first_aid_handler = FirstAidHandler()
    food_handler = FoodHandler()
    grooming_handler = GroomingSuppliesHandler()
    order_handler = OrderHandler(categories=categories)

    while True:
        choice = get_menu_choice()

        if choice == "0":
            employee_access()
        elif choice == "1":
            bird_handler.display_birds()
        elif choice == "2":
            animal_handler.display_animals()
        elif choice == "3":
            cage_handler.display_cages()
        elif choice == "4":
            first_aid_handler.display_firstaid()
        elif choice == "5":
            food_handler.display_foods()
        elif choice == "6":
            grooming_handler.display_grooming_supplies()
        elif choice == "7":
            breeding_bird_handler.display_breeding_supplies()
        elif choice == "8":
            order_handler.manage_order(order)
        elif choice == "9":
            print("\nThank you for visiting Blue Parrot!")
            break
        else:
            print("\nInvalid selection. Please choose 0-9.")


if __name__ == "__main__":
    main()