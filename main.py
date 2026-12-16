from app.banner import display_banner
from app.catalog import browse_products, load_product_categories
from app.order import complete_purchase, review_order
from app.handlers.breeding_supplies_handler import BreedingSuppliesHandler
from app.handlers.cage_handler import CageHandler
from app.handlers.animal_handler import AnimalHandler
from app.handlers.bird_handler import BirdHandler
from app.handlers.first_aid_handler import FirstAidHandler
from app.handlers.food_handler import FoodHandler
from app.handlers.grooming_supplies_handler import GroomingSuppliesHandler
from app.menu import get_menu_choice
from app.utilities.csv_reader import read_csv
from objects.bird import Bird

animal_handler = AnimalHandler()
bird_handler = BirdHandler()
breeding_bird_handler = BreedingSuppliesHandler()
cage_handler = CageHandler()
first_aid_handler = FirstAidHandler()
food_handler = FoodHandler()
grooming_handler = GroomingSuppliesHandler()
#order_handler = OrderHandler()

order = []

def main():
    

    display_banner()

    categories = load_product_categories()
    order = []
    
    while True:
        choice = get_menu_choice()

        if choice == "0":
            print("\nSecret Employee Section HERE...")
            break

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
            print("\nOrder Stuff goes here...")
            #order_handler.review_order(order)

        elif choice == "9":
            print("\nThank you for visiting Blue Parrot!")
            break

        else:
            print("\nInvalid selection. Please choose 1-9.")

if __name__ == "__main__":
    main()
