import csv
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from app.discount.discountTypeEnum import DiscountTypeEnum
from app.discount.discount_service import discountService
from app.objects.orderItem import OrderItem

DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data"
FINAL_BILLS_CSV = DATA_DIR / "final_bills.csv"

BILL_FIELDS = [
    "order_id",
    "order_date",
    "category",
    "product_name",
    "quantity",
    "unit_price",
    "line_subtotal",
    "discount_type",
    "discount_pct",
    "discounted_line_total",
    "order_subtotal",
    "final_bill_total",
]


class Order:
    def __init__(self, discount_type=DiscountTypeEnum.NO_DISCOUNT):
        self.items = []
        self.discount_type = discount_type
        self.order_id = uuid4().hex[:8].upper()

    def add_item(self, name, price, category="", quantity=1):
        unit_price = float(price)
        for item in self.items:
            if (
                item.name == name
                and item.category == category
                and item.price == unit_price
            ):
                item.quantity += quantity
                return

        new_item = OrderItem(name, unit_price, category, quantity)
        self.items.append(new_item)

    def clear(self):
        self.items.clear()
        self.discount_type = DiscountTypeEnum.NO_DISCOUNT
        self.order_id = uuid4().hex[:8].upper()

    def is_empty(self):
        return len(self.items) == 0

    def subtotal(self):
        total = 0.0
        for item in self.items:
            total += item.line_subtotal()
        return total

    def final_total(self):
        return discountService(self.subtotal(), self.discount_type)

    def discount_amount(self):
        saved = self.subtotal() - self.final_total()
        return saved if saved > 0 else 0.0

    def to_csv_rows(self, order_date=None):
        timestamp = order_date
        if timestamp is None:
            timestamp = datetime.now().astimezone().isoformat(timespec="seconds")

        sub = self.subtotal()
        final = self.final_total()
        disc_pct = round(self.discount_type.value * 100)

        rows = []
        for item in self.items:
            line_sub = item.line_subtotal()
            discounted_line = discountService(line_sub, self.discount_type)
            rows.append(
                {
                    "order_id": self.order_id,
                    "order_date": timestamp,
                    "category": item.category,
                    "product_name": item.name,
                    "quantity": item.quantity,
                    "unit_price": f"{item.price:.2f}",
                    "line_subtotal": f"{line_sub:.2f}",
                    "discount_type": self.discount_type.name,
                    "discount_pct": f"{disc_pct}%",
                    "discounted_line_total": f"{discounted_line:.2f}",
                    "order_subtotal": f"{sub:.2f}",
                    "final_bill_total": f"{final:.2f}",
                }
            )
        return rows


def save_final_bill_csv(order, csv_path=FINAL_BILLS_CSV):
    """Append itemized lines and the discounted final bill to CSV."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = csv_path.exists() and csv_path.stat().st_size > 0
    rows = order.to_csv_rows()

    with csv_path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=BILL_FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerows(rows)

    return csv_path