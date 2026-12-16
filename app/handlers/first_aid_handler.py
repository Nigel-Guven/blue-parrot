
from app.utilities.csv_reader import read_csv


class FirstAidHandler:

    def __init__(self):
        self.firstaid = read_csv("data/firstaid.csv")

    def display_firstaid(self):
        while True:
            print("\n========== FIRST AID SUPPLIES ==========")
            print(f"{'No.':<6}{'Name':<25}{'Price':>10}")
            print("-" * 43)

            for index, supply in enumerate(self.firstaid, start=1):
                price_str = f"€{float(supply['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{supply['name']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a supply BY NUMBER to view details.")
            print("Enter 'all' to view all supply details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for supply in self.firstaid:
                    self.display_supply_details(supply)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.firstaid):
                supply = self.firstaid[int(choice) - 1]
                self.display_supply_details(supply)

            else:
                print("Invalid selection. Please try again.")

    def display_supply_details(self, supply):
        print("\n" + "=" * 48)
        print("              FIRST AID DETAILS")
        print("=" * 48)

        for key, value in supply.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)
