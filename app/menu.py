def display_banner():
    print("""
    ==========================================
              BLUE PARROT PET SHOP
    ==========================================
    """)


def display_menu():
    print("\n========== PET SHOP MENU ==========")
    print("1. List birds")
    print("2. List animals and prices")
    print("3. Add an animal")
    print("4. Show an animal's price")
    print("5. Review order")
    print("6. Exit")
    print("===================================")


def get_menu_choice():
    display_menu()
    return input("Choose an option: ").strip()