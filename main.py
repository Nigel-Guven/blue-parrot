from animals import add_animal, display_animal_age, display_animal_price, display_animals
from app.banner import display_banner
from app.csv_reader import read_csv
from objects.bird import Bird
from objects.food import show_food_details, add_food, remove_food
from objects.firstAid import show_firstaid_details, add_firstaid_item, remove_firstaid_item
animals = read_csv("data/animals.csv")
birds = read_csv("data/birds.csv")
cages = read_csv("data/cages.csv")

animals = read_csv("data/animals.csv")
birds = read_csv("data/birds.csv")
cages = read_csv("data/cages.csv")
firstaid = read_csv("data/firstaid.csv")
foods = read_csv("data/foods.csv")
breeding_supplies = read_csv("data/breeding.supplies.csv")
grooming_supplies = read_csv("data/grooming.supplies.csv")


def main():
    print("\tWelcome to the Blue Parrot Pet Shop!")

    display_banner()

    while True:
        print("\nPet Shop Menu")
        print("1. List birds")
        print("2. List animals and prices")
        print("3. Add an animal")
        print("4. Show an animal's price")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            print("\nAvailable Birds:")
            for bird in birds:
                print(bird["species"])
                print(bird["price"])
        elif choice == "2":
            display_animals()
        elif choice == "3":
            add_animal()
        elif choice == "4":
            display_animal_age()
        elif choice == "5":
            display_animal_price()
        elif choice == "7":
            print("\nAvailable Foods:")
            for food in foods:
                print(food["food_name"])
                print(food["price"])
        elif choice == "8":
            print("\nAvailable First Aid Items:")
            for item in firstaid:
                print(item["name"])
                print(item["price"])
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose an option from 1 to 6.")

if __name__ == "__main__":
    main()
