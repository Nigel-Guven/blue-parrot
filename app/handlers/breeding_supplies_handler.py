
from app.utilities.csv_reader import read_csv


class BreedingSuppliesHandler:

    def __init__(self):
        self.breeding_supplies = read_csv("data/breeding_supplies.csv")

    def display_breeding_supplies(self):
        while True:
            print("\n========== BREEDING SUPPLIES ==========")
            print(f"{'No.':<6}{'Product':<25}{'Price':>10}")
            print("-" * 43)

            for index, supply in enumerate(self.breeding_supplies, start=1):
                price_str = f"€{float(supply['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{supply['name']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a product BY NUMBER to view details.")
            print("Enter 'all' to view all product details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for supply in self.breeding_supplies:
                    self.display_supply_details(supply)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.breeding_supplies):
                supply = self.breeding_supplies[int(choice) - 1]
                self.display_supply_details(supply)

            else:
                print("Invalid selection. Please try again.")

    def display_supply_details(self, supply):
        print("\n" + "=" * 48)
        print("           BREEDING SUPPLY DETAILS")
        print("=" * 48)

        for key, value in supply.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)
