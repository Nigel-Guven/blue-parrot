from app.discount.discountTypeEnum import DiscountTypeEnum
from app.discount.discount_service import discountService

employees = {
    "1001": {
        "name": "Maryam K",
        "password": "Maryam123",
        "department": "All Supplies",
        "max_discount": 10,
    },
    "1002": {
        "name": "Kamali M",
        "password": "Kamali123",
        "department": "Animals and Birds",
        "max_discount": 15,
    },
    "1003": {
        "name": "Chelsie F",
        "password": "Chelsie123",
        "department": "Food and First Aid",
        "max_discount": 10,
    },
    "1004": {
        "name": "Nigel G",
        "password": "Nigel123",
        "department": "Cages",
        "max_discount": 20,
    },
}


def _prompt_float(prompt: str) -> float | None:
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        print("Invalid number. Please enter a numeric value.")
        return None


def _select_discount_type() -> DiscountTypeEnum | None:
    print("\n--- SELECT DISCOUNT TYPE ---")
    options = list(DiscountTypeEnum)
    for idx, disc in enumerate(options, start=1):
        effective_off = (1.0 - disc.value) * 100
        print(f"{idx}. {disc.name} ({effective_off:.0f}% off | multiplier: {disc.value})")

    raw = input("Choose discount option: ").strip()
    if raw.isdigit() and 1 <= int(raw) <= len(options):
        return options[int(raw) - 1]

    print("Invalid discount selection.")
    return None


def employee_login() -> dict | None:
    print("\n===== BLUE PARROT =====")
    print("EMPLOYEE LOGIN")

    name = input("Enter your name: ").strip()
    employee_id = input("Enter your Employee ID: ").strip()
    password = input("Enter your password: ").strip()

    employee = employees.get(employee_id)
    if (
        employee is not None
        and employee["name"].lower() == name.lower()
        and employee["password"] == password
    ):
        print("\nLogin successful!")
        print(f"Welcome, {employee['name']}!")
        return employee

    print("\nInvalid details. Access denied.")
    return None


def display_employee_details(employee: dict) -> None:
    print("\n--- EMPLOYEE DETAILS ---")
    print(f"Name: {employee['name']}")
    print(f"Department: {employee['department']}")
    print(f"Maximum Discount: {employee['max_discount']}%")


def apply_discount(total: float, discount_type: DiscountTypeEnum) -> float:
    final_price = discountService(total, discount_type)
    effective_off = (1.0 - discount_type.value) * 100

    print("\n--- CUSTOMER DISCOUNT ---")
    print(f"Discount Type: {discount_type.name}")
    print(f"Original Price: €{total:.2f}")
    print(f"Discount Applied: {effective_off:.0f}% (multiplier: {discount_type.value})")
    print(f"Final Price: €{final_price:.2f}")
    return final_price


def _handle_discount_prompt(employee: dict) -> None:
    total = _prompt_float("Enter order total: €")
    if total is None or total <= 0:
        print("Invalid order total. Must be greater than 0.")
        return

    discount_type = _select_discount_type()
    if discount_type is None:
        return

    effective_off = (1.0 - discount_type.value) * 100
    if effective_off <= employee["max_discount"]:
        apply_discount(total, discount_type)
    else:
        print("Discount exceeds your authorization limit.")
        print(f"Selected discount: {effective_off:.0f}% | Your max discount: {employee['max_discount']}%.")


def employee_access() -> None:
    employee = employee_login()
    if employee is None:
        return

    while True:
        print("\n===== EMPLOYEE MENU =====")
        print("1. View Employee Details")
        print("2. Apply Customer Discount")
        print("3. Logout")

        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            display_employee_details(employee)
        elif choice == "2":
            _handle_discount_prompt(employee)
        elif choice == "3":
            print("You have logged out successfully!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    employee_access()