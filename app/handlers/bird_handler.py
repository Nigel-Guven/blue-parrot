from app.utilities.csv_reader import read_csv


class BirdHandler:

    def __init__(self):
        self.birds = read_csv("data/birds.csv")

    def display_birds(self):
        while True:
            print("\n========== AVAILABLE BIRDS ==========")
            print(f"{'No.':<6}{'Species':<25}{'Price':>10}")
            print("-" * 43)

            for index, bird in enumerate(self.birds, start=1):
                price_str = f"€{float(bird['price']):.2f}"
                print(
                    f"{index:<6}"
                    f"{bird['species']:<25}"
                    f"{price_str:>10}"
                )

            print("\nEnter a bird BY NUMBER to view details.")
            print("Enter 'all' to view all bird details.")
            print("Enter 'back' to return to the main menu.")

            choice = input("\nYour selection: ").strip().lower()

            if choice == "back":
                break

            elif choice == "all":
                for bird in self.birds:
                    self.display_bird_details(bird)

            elif choice.isdigit() and 1 <= int(choice) <= len(self.birds):
                bird = self.birds[int(choice) - 1]
                self.display_bird_details(bird)

            else:
                print("Invalid selection. Please try again.")

    def display_bird_details(self, bird):
        print("\n" + "=" * 48)
        print("                 BIRD DETAILS")
        print("=" * 48)

        for key, value in bird.items():
            label = key.replace("_", " ").title()

            if key == "price":
                value = f"€{float(value):.2f}"

            print(f"{label + ':':<22}{value}")

        print("=" * 48)