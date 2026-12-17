# Group 4 – Contributions

## Group Members

| Member | Name | Student ID |
|---|---|---|
| Member A | Cycilia Yuniarti | 2606819676 |
| Member B | Zahra Anindya | 2606780150 |
| Member C | Muhammad Naufal Hafiy | 2606779445 |

## Individual Contributions

### Member A: Data and Class Design
**Name:** Cycilia Yuniarti  
**Student ID:** 2606819676

Responsible for developing the main classes and managing the cafeteria's data structures.

**Classes and methods developed:**
- `MenuItem`
  - `__init__()`
  - `is_available()`
  - `reduce_stock()`
- `Order`
  - `__init__()`
  - `add_item()`
  - `get_total_items()`
- `Cafeteria`
  - `__init__()`
  - `add_menu_item()`
  - `find_item()`
  - `save_order()`

**Features implemented:**
- Storing menu item information, including ID, name, price, and stock.
- Managing customer orders and ordered item quantities.
- Checking item availability and preventing insufficient stock.
- Automatically updating stock when items are ordered.
- Managing the cafeteria menu and completed order history.
- Validating menu item and customer information.

### Member B: Program Logic and Discount System
**Name:** Zahra Anindya  
**Student ID:** 2606780150

Responsible for implementing the program's discount logic, price calculations, and testing.

**Functions developed:**
- `is_valid_code()`
- `calculate_total()`
- `test_is_valid_code()`
- `test_calculate_total()`

**Features implemented:**
- Creating the discount code dictionary (`DISCOUNTS`).
- Implementing the `MABA10` discount code, which provides a 10% discount.
- Validating discount codes regardless of letter case.
- Calculating order subtotals based on item prices and quantities.
- Calculating discount amounts and final payment totals.
- Handling invalid discount codes using `ValueError`.
- Testing valid, invalid, and empty discount codes.
- Testing total calculations with and without discounts, including invalid discount codes.

### Member C: User Interface and Input/Output
**Name:** Muhammad Naufal Hafiy  
**Student ID:** 2606779445

Responsible for developing the user interface, input validation, and output formatting.

**Functions developed:**
- `get_int()`
- `rupiah()`
- `show_menu()`
- `take_order()`
- `print_receipt()`
- `main()`

**Features implemented:**
- Creating the interactive cafeteria main menu.
- Displaying available menu items, prices, and stock.
- Validating customer input and menu selections.
- Allowing customers to select food and drink items and specify quantities.
- Handling empty customer names and invalid selections.
- Formatting prices in Indonesian Rupiah (Rp).
- Collecting discount codes and handling invalid codes.
- Displaying customer receipts with item details, subtotal, discount, and final payment.
- Saving completed orders to the cafeteria's order history.

## Collaboration

All three members contributed to the development of the Campus Cafeteria Ordering System using a shared GitHub repository.
The project was divided into three main responsibilities: class and data management, program logic and calculations, and user interface and input/output handling.
Each member implemented their assigned section and contributed to integrating the components into the final program.
