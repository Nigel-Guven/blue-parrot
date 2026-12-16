import csv
from pathlib import Path


ANIMALS_CSV = Path(__file__).resolve().parent / "data" / "animals.csv"


class Animal:
    def __init__(self, species, price, country_of_origin, age, gender):
        self.species = species
        self.price = price
        self.country_of_origin = country_of_origin
        self.age = age
        self.gender = gender

    def display_info(self):
        print(f"Species: {self.species}")
        print(f"Price: €{self.price:.2f}")
        print(f"Origin: {self.country_of_origin}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")


def load_animals():
    """Load animal records from the CSV file into Animal objects."""
    with ANIMALS_CSV.open("r", newline="", encoding="utf-8") as file:
        return {
            row["name"]: Animal(
                row["name"],
                float(row["price"]),
                row["origin"],
                row["age"],
                row["gender"],
            )
            for row in csv.DictReader(file)
        }


animals = load_animals()


def display_animals():
    """Print each animal's name and price."""
    print("\nAvailable Animals:")
    for animal in animals.values():
        print(f"{animal.species}: €{animal.price:.2f}")


def add_animal():
    """Prompt for an animal's details, then add it to the catalog."""
    name = input("Enter animal name: ").strip()
    if not name:
        print("Animal name cannot be empty.")
        return

    if any(existing.lower() == name.lower() for existing in animals):
        print(f"{name} is already in the catalog.")
        return

    try:
        price = float(input("Enter animal price (€): ").strip())
        if price < 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid non-negative price.")
        return

    age = input("Enter animal age: ").strip() or "Unknown"
    gender = input("Enter animal gender (Male/Female): ").strip().capitalize()
    if gender not in {"Male", "Female"}:
        print("Please enter Male or Female.")
        return
    origin = input("Enter animal origin: ").strip() or "Unknown"

    new_animal = Animal(name, price, origin, age, gender)
    try:
        with ANIMALS_CSV.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file, fieldnames=["name", "price", "age", "gender", "origin"]
            )
            writer.writerow(
                {
                    "name": name,
                    "price": f"{price:.2f}",
                    "age": age,
                    "gender": gender,
                    "origin": origin,
                }
            )
    except OSError as error:
        print(f"Could not save {name} to the animal CSV: {error}")
        return

    animals[name] = new_animal
    print(f"{name} added at €{price:.2f}.")


def display_animal_price():
    """Prompt for an animal and print its price, if it is in the catalog."""
    name = input("Enter animal name: ").strip()
    for animal in animals.values():
        if animal.species.lower() == name.lower():
            print(f"{animal.species}: €{animal.price:.2f}")
            return
    print(f"{name or 'That animal'} is not in the catalog.")


def display_animal_age():
    """Prompt for an animal and print only its age."""
    name = input("Enter animal name: ").strip()
    for animal in animals.values():
        if animal.species.lower() == name.lower():
            print(f"{animal.species} age: {animal.age}")
            return
    print(f"{name or 'That animal'} is not in the catalog.")


if __name__ == "__main__":
    display_animals()
    display_animal_price()
