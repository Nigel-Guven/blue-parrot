import csv
from datetime import datetime
from pathlib import Path
from uuid import uuid4


ORDERS_CSV = Path(__file__).resolve().parent.parent / "data" / "orders.csv"
ORDER_FIELDS = [
    "order_id",
    "order_date",
    "category",
    "product_name",
    "quantity",
    "unit_price",
    "line_total",
    "order_total",
]


def add_to_order(order, name, price, category=""):
    """Add a product to the cart, combining repeated products into a quantity."""
    price = float(price)
    for item in order:
        if (
            item["name"] == name
            and item["category"] == category
            and item["price"] == price
        ):
            item["quantity"] += 1
            return

    order.append(
        {"category": category, "name": name, "price": price, "quantity": 1}
    )


def order_total(order):
    return sum(item["price"] * item["quantity"] for item in order)


def review_order(order):
    if not order:
        print("Your order is empty. Browse products to add items first.")
        return

    print("\nCurrent Order")
    print("-" * 58)
    for item in order:
        line_total = item["price"] * item["quantity"]
        category = f" [{item['category']}]" if item["category"] else ""
        print(
            f"{item['name']}{category}  x{item['quantity']}  "
            f"€{item['price']:.2f} each  =  €{line_total:.2f}"
        )
    print("-" * 58)
    print(f"Order total: €{order_total(order):.2f}")


def save_order(order):
    """Append a completed order to the order-history CSV."""
    order_id = uuid4().hex[:8].upper()
    order_date = datetime.now().astimezone().isoformat(timespec="seconds")
    total = order_total(order)
    file_exists = ORDERS_CSV.exists() and ORDERS_CSV.stat().st_size > 0

    with ORDERS_CSV.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=ORDER_FIELDS)
        if not file_exists:
            writer.writeheader()
        for item in order:
            writer.writerow(
                {
                    "order_id": order_id,
                    "order_date": order_date,
                    "category": item["category"],
                    "product_name": item["name"],
                    "quantity": item["quantity"],
                    "unit_price": f"{item['price']:.2f}",
                    "line_total": f"{item['price'] * item['quantity']:.2f}",
                    "order_total": f"{total:.2f}",
                }
            )


def complete_purchase(order):
    if not order:
        print("Your order is empty. Browse products to add items first.")
        return

    review_order(order)
    confirmation = input("Complete and save this purchase? (y/n): ").strip().lower()
    if confirmation != "y":
        print("Purchase not completed. Your order is still in the cart.")
        return

    try:
        save_order(order)
    except OSError as error:
        print(f"Could not save your order: {error}")
        return

    order.clear()
    print(f"Purchase saved to {ORDERS_CSV.name}. Thank you!")
