animals = {
    "Rabbit": 35.00,
    "Hamster": 15.00,
    "Guinea Pig": 30.00,
    "Mouse": 10.00,
    "Gerbil": 18.00,
    "Rat": 20.00,
    "Turtle": 45.00,
    "Goldfish": 5.00,
}


def display_animals():
    """Print every animal and its price."""
    print("\nAvailable Animals:")
    for name, price in animals.items():
        print(f"{name}: €{price:.2f}")


def add_animal():
    """Prompt for an animal and price, then add it to the catalog."""
    name = input("Enter animal name: ").strip()
    if not name:
        print("Animal name cannot be empty.")
        return

    if any(existing.lower() == name.lower() for existing in animals):
        print(f"{name} is already in the catalog.")
        return

    try:
        price = float(input("Enter animal price (£): ").strip())
        if price < 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid non-negative price.")
        return

    animals[name] = price
    print(f"{name} added at £{price:.2f}.")


def display_animal_price():
    """Prompt for an animal and print its price, if it is in the catalog."""
    name = input("Enter animal name: ").strip()
    for animal, price in animals.items():
        if animal.lower() == name.lower():
            print(f"{animal}: £{price:.2f}")
            return
    print(f"{name or 'That animal'} is not in the catalog.")
