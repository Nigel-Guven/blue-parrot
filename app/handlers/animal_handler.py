
from app.utilities.csv_reader import read_csv


class AnimalHandler:

    def __init__(self):
        self.animals = read_csv("data/animals.csv")

    def display_animals(self):
        while True:
            print("\n========== AVAILABLE ANIMALS ==========")
            print(f"{'No.':<6}{'Species':<25}{'Price':>10}")
            print("-" * 43)

            for index, animal in enumerate(self.animals, start=1):
                price_str = f"€{float(animal['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{animal['species']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter an animal BY NUMBER to view details.")
            print("Enter 'all' to view all animal details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for animal in self.animals:
                    self.display_animal_details(animal)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.animals):
                animal = self.animals[int(choice) - 1]
                self.display_animal_details(animal)

            else:
                print("Invalid selection. Please try again.")

    def display_animal_details(self, animal):
        print("\n" + "=" * 48)
        print("                ANIMAL DETAILS")
        print("=" * 48)

        for key, value in animal.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)
