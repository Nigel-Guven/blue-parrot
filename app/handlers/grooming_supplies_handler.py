from app.utilities.csv_reader import read_csv


class GroomingSuppliesHandler:

    def __init__(self):
        self.grooming_supplies = read_csv("data/grooming_supplies.csv")

    def display_grooming_supplies(self):
        while True:
            print("\n========== AVAILABLE GROOMING SUPPLIES ==========")
            print(f"{'No.':<6}{'Name':<25}{'Price':>10}")
            print("-" * 43)

            for index, item in enumerate(self.grooming_supplies, start=1):
                price_str = f"€{float(item['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{item['name']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a grooming supply BY NUMBER to view details.")
            print("Enter 'all' to view all grooming supply details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for item in self.grooming_supplies:
                    self.display_grooming_supply_details(item)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.grooming_supplies):
                item = self.grooming_supplies[int(choice) - 1]
                self.display_grooming_supply_details(item)

            else:
                print("Invalid selection. Please try again.")

    def display_grooming_supply_details(self, item):
        print("\n" + "=" * 48)
        print("            GROOMING SUPPLY DETAILS")
        print("=" * 48)

        for key, value in item.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)