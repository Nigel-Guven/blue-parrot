
from app.utilities.csv_reader import read_csv


class CageHandler:

    def __init__(self):
        self.cages = read_csv("data/cages.csv")

    def display_cages(self):
        while True:
            print("\n========== AVAILABLE CAGES ==========")
            print(f"{'No.':<6}{'Cage Type':<25}{'Price':>10}")
            print("-" * 43)

            for index, cage in enumerate(self.cages, start=1):
                price_str = f"€{float(cage['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{cage['cage_type']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a cage BY NUMBER to view details.")
            print("Enter 'all' to view all cage details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for cage in self.cages:
                    self.display_cage_details(cage)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.cages):
                cage = self.cages[int(choice) - 1]
                self.display_cage_details(cage)

            else:
                print("Invalid selection. Please try again.")

    def display_cage_details(self, cage):
        print("\n" + "=" * 48)
        print("                 CAGE DETAILS")
        print("=" * 48)

        for key, value in cage.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)
