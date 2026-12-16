def display_banner():
    print("""
    ==========================================
              BLUE PARROT PET SHOP
    ==========================================
    """)


def display_menu():
    print("\n========== PET SHOP MENU ==========")
    print("1. List Birds")
    print("2. List Animals")
    print("3. List Bird Cages")
    print("4. List First Aid Supplies")
    print("5. List Food Supplies")
    print("6. List Grooming Supplies")
    print("7. List Breeding Supplies")
    print("8. Make an Order")
    print("9. Exit")
    print("===================================")


def get_menu_choice():
    display_menu()
    return input("Choose an option: ").strip()