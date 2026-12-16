from app.utilities.csv_reader import read_csv


class FoodHandler:

    def __init__(self):
        self.foods = read_csv("data/foods.csv")

    def display_foods(self):
        while True:
            print("\n========== AVAILABLE FOODS ==========")
            print(f"{'No.':<6}{'Food Name':<25}{'Price':>10}")
            print("-" * 43)

            for index, food in enumerate(self.foods, start=1):
                price_str = f"€{float(food['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{food['food_name']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a food BY NUMBER to view details.")
            print("Enter 'all' to view all food details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for food in self.foods:
                    self.display_food_details(food)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.foods):
                food = self.foods[int(choice) - 1]
                self.display_food_details(food)

            else:
                print("Invalid selection. Please try again.")

    def display_food_details(self, food):
        print("\n" + "=" * 48)
        print("                 FOOD DETAILS")
        print("=" * 48)

        for key, value in food.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)