employees = {

    "1001": {
        "name": "Maryam K",
        "password": "Maryam123",
        "department": "All Supplies",
        "max_discount": 10
    },

    "1002": {
        "name": "Kamali M",
        "password": "Kamali123",
        "department": "Animals and Birds",
        "max_discount": 15
    },

    "1003": {
        "name": "Chelsie F",
        "password": "Chelsie123",
        "department": "Food and First Aid",
        "max_discount": 10
    },

    "1004": {
        "name": "Nigel G",
        "password": "Nigel123",
        "department": "Cages",
        "max_discount": 20
    }
}

def employee_login():

    print("\n===== BLUE PARROT =====")
    print("EMPLOYEE LOGIN")

    name = input("Enter your name: ")
    employee_id = input("Enter your Employee ID: ")
    password = input("Enter your password: ")

    if employee_id in employees:

        employee = employees[employee_id]

        if (employee["name"].lower() == name.lower()
                and employee["password"] == password):

            print("\nLogin successful!")
            print(f"Welcome, {employee['name']}!")

            return employee

    print("\nInvalid details. Access denied.")
    return None

def display_employee_details(employee):

    print("\n--- EMPLOYEE DETAILS ---")
    print(f"Name: {employee['name']}")
    print(f"Department: {employee['department']}")
    print(f"Maximum Discount: {employee['max_discount']}%")


def apply_discount(total, discount):

    final_price = total - (total * discount / 100)

    print("\n--- CUSTOMER DISCOUNT ---")
    print(f"Original Price: €{total:.2f}")
    print(f"Discount: {discount}%")
    print(f"Final Price: €{final_price:.2f}")

def employee_access():

    employee = employee_login()

    if employee is not None:

        while True:

            print("\n===== EMPLOYEE MENU =====")
            print("1. View Employee Details")
            print("2. Apply Customer Discount")
            print("3. Logout")

            choice = input("Choose an option: ")

            if choice == "1":

                display_employee_details(employee)

            elif choice == "2":

                total = float(input("Enter order total: €"))
                discount = float(input("Enter discount percentage: "))

                if total > 0 and 0 <= discount <= employee["max_discount"]:

                    apply_discount(total, discount)

                else:

                    print("Invalid amount or discount.")
                    print(f"Your maximum discount is {employee['max_discount']}%.")

            elif choice == "3":

                print("You have logged out successfully!")
                break

            else:

                print("Invalid option. Please try again.")
employee_access()