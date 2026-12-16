def add_to_order(order, name, price):
    order.append({"name": name, "price": float(price)})

def review_order(order):
    if not order:
        print("Your order is empty. Choose option 9 to add a product first.")
        return

    total = 0
    print("\nCurrent Order:")
    for item in order:
        print(f"{item['name']}: €{item['price']:.2f}")
        total += item["price"]

    print(f"Total: €{total:.2f}")


def complete_purchase(order):
    if not order:
        print("Your order is empty.")
        return

    review_order(order)
    confirmation = input("Complete this purchase? (y/n): ").strip().lower()
    if confirmation == "y":
        order.clear()
        print("Purchase completed. Thank you!")
    else:
        print("Purchase not completed. Your order is still saved.")
