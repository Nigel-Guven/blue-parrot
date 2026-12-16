# 🦜 Blue Parrot Pet Shop

A Python-based terminal application that simulates a pet shop shopping and point-of-sale experience. Customers can browse product categories, inspect item details, build an order, review subtotals and discounts, and export itemized final bills to CSV.

## 👥 Project Team

| Team Member |
|---|
| Chelsie |
| Maryam |
| Kamali |
| Nigel |

## 🏪 Project Overview

**Pet Shop Name:** Blue Parrot

The application provides a terminal-based user interface where customers can browse available products across categories, view product details, manage their active order, apply discounts, and save completed bills.

## 🎯 Project Requirements

### Tasks

- Finish the objects
- Menu Display
- Order
- Employee Access Part

### Customer Features

- [x] Display a menu of available products and categories.
- [x] Browse and select products.
- [x] Add multiple products to an order (with automatic quantity grouping for matching items).
- [x] View additional details about individual products.
- [x] Review their current order with subtotals, discount breakdown, and final total.
- [x] View an order summary and export the final bill to CSV upon checkout.

### Employee Features

- [x] Access employee functionality from the main menu.
- [x] Apply promotional discounts (`DiscountTypeEnum` / `discountService`) to customer orders.

### User Interface

- [x] Python terminal-based interface.
- [x] Display clear navigation menus.
- [x] Allow users to select menu options.
- [x] Provide clear feedback following user actions.

## 📦 Product Categories

The pet shop offers the following product categories loaded from CSV files in `data/`:

| Category | Description | CSV Source |
|---|---|---|
| 🦜 Birds | Birds available for purchase. | `data/birds.csv` |
| 🍎 Food | Food and nutritional products for pets. | `data/foods.csv` |
| 🏠 Cages | Cages and pet enclosures. | `data/cages.csv` |
| 🧴 Grooming Supplies | Grooming products and accessories. | `data/grooming_supplies.csv` |
| 🥚 Breeding Supplies | Products and equipment for breeding. | `data/breeding_supplies.csv` |
| 🩹 First Aid | First aid and animal care products. | `data/firstaid.csv` |
| 🐾 Animals | Other animals available in the shop. | `data/animals.csv` |

## 🐾 Animals

Animals are one of the product categories. Their details are loaded from `data/animals.csv` and shown when browsing or viewing product details.

## 🧾 Order & Bill Export

- **Domain Objects (`app/objects/`):** `Order` and `OrderItem` manage line items, quantities, subtotals, discount calculation, and order resets after checkout.
- **Order Flow (`app/handlers/order_handler.py` & `app/catalog.py`):** Supports adding items from categories, reviewing the current order, selecting a discount type, and confirming checkout.
- **CSV Export (`app/objects/order.py`):** Appends itemized line details, discount metadata, order subtotal, and final bill total to `data/final_bills.csv`.

## 🛠️ Technologies

- **Language:** Python
- **Interface:** Python Terminal
- **Data Storage:** CSV files in `data/` (product catalogs and `data/final_bills.csv` for exported bills)

## 🚀 Getting Started

1. Clone or download the project repository.
2. Ensure Python is installed.
3. Navigate to the project directory.
4. Run the main Python application.

```bash
python main.py