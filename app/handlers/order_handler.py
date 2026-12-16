from app.catalog import browse_products
from app.discount.discountTypeEnum import DiscountTypeEnum
from app.objects.order import FINAL_BILLS_CSV, Order, save_final_bill_csv


class OrderHandler:
    def __init__(self, categories: list[dict] | None = None) -> None:
        self.categories = categories or []

    def add_products_from_catalog(self, order: Order) -> None:
        if not self.categories:
            print("\nNo product categories loaded.")
            return
        browse_products(self.categories, order)

    def _choose_discount(self, order: Order) -> None:
        print("\nSelect Discount Type:")
        options = list(DiscountTypeEnum)
        for idx, disc in enumerate(options, start=1):
            pct_off = disc.value * 100
            print(f"{idx}. {disc.name} ({pct_off:.0f}% off | mult: {disc.value})")

        raw = input("Choose discount number (or press Enter to keep current): ").strip()
        if not raw:
            return
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            order.discount_type = options[int(raw) - 1]
            print(f"Applied {order.discount_type.name}.")
        else:
            print("Invalid discount choice. Keeping current discount.")

    def review_order(self, order: Order) -> None:
        if order.is_empty():
            print("\nYour order is empty. Add items from the catalog first.")
            return

        print(f"\nCurrent Order [ID: {order.order_id}]")
        print("-" * 64)
        for item in order.items:
            cat_label = f" [{item.category}]" if item.category else ""
            print(
                f"{item.name}{cat_label}  x{item.quantity}  "
                f"€{item.price:.2f} each  =  €{item.line_subtotal():.2f}"
            )
        print("-" * 64)
        print(f"Subtotal:         €{order.subtotal():.2f}")
        if order.discount_type != DiscountTypeEnum.NO_DISCOUNT:
            pct_off = order.discount_type.value * 100
            print(
                f"Discount ({order.discount_type.name}, {pct_off:.0f}% off): "
                f"-€{order.discount_amount():.2f}"
            )
        print(f"Final Bill Total: €{order.final_total():.2f}")

    def checkout_and_export(self, order: Order, csv_path=FINAL_BILLS_CSV) -> None:
        if order.is_empty():
            print("\nYour order is empty. Add items from the catalog first.")
            return

        self._choose_discount(order)
        self.review_order(order)

        confirm = input("\nConfirm final bill and save to CSV? (y/n): ").strip().lower()
        if confirm != "y":
            print("Checkout cancelled. Order kept in cart.")
            return

        try:
            saved_path = save_final_bill_csv(order, csv_path)
        except OSError as exc:
            print(f"Failed to write final bill CSV: {exc}")
            return

        print(
            f"\nFinal bill (€{order.final_total():.2f}) saved to '{saved_path.name}' "
            f"(Order ID: {order.order_id})."
        )
        order.clear()

    def manage_order(self, order: Order) -> None:
        while True:
            print("\n===== ORDER & BILLING MENU =====")
            print("1. Browse & Add Products (All Categories)")
            print("2. Review Current Order")
            print("3. Apply / Change Discount")
            print("4. Finalize & Export Bill to CSV")
            print("0. Back to Main Menu")

            choice = input("Choose an option: ").strip()
            if choice == "1":
                self.add_products_from_catalog(order)
            elif choice == "2":
                self.review_order(order)
            elif choice == "3":
                self._choose_discount(order)
            elif choice == "4":
                self.checkout_and_export(order)
            elif choice == "0":
                break
            else:
                print("Invalid option. Please choose 0-4.")