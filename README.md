# Group 4 – Case Study 2: Campus Cafeteria Ordering System

## 1. Project Description

The **Campus Cafeteria Ordering System** is a command-line application developed using Python. It simulates a simple cafeteria ordering process where customers can view the available menu, select food and drinks, specify quantities, apply discount codes, and receive a payment receipt.

The program also manages menu item stock, validates user input, and automatically calculates the final payment.

## 2. Group Members

| Role | Full Name | Student ID |
|---|---|---|
| Member A | Cycilia Yuniarti | 2606819676 |
| Member B | Zahra Anindya | 2606780150 |
| Member C | Muhammad Naufal Hafiy | 2606779445 |

## 3. Links

**GitHub Repository Link:**  
https://github.com/naufalhafiy95-png/Case-Study-2--Compting

**Demonstration Video Link:**

https://drive.google.com/file/d/1w5PcKS0Ggi1ViaR1kzm0rc2FN4KYvfzX/view?usp=drive_link

## 4. Technologies used

- **Programming Language:** Python
- **Python Version:** Python 3.14.11
- **Interface:** Command-Line Interface (CLI)
- **External Libraries:** None (uses Python built-in features).

## 5. Features

| Feature | Description |
|---|---|
| Show Menu | Displays food and drink items, prices, and available stock. |
| Place Order | Allows customers to select menu items and quantities. |
| Stock Management | Automatically reduces stock after an item is ordered. |
| Discount Code | Supports the `MABA10` code for a 10% discount. |
| Input Validation | Handles invalid numbers, out-of-range selections, and empty customer names. |
| Receipt Generation | Displays ordered items, subtotal, discount, and final payment. |
| Order History | Saves completed orders during the program session. |

**Discount code for testing:** `MABA10` (10% discount).

## 6. How to run the program

**Requirements:**
- Python 3 installed.

**Steps:**

1. Clone the repository:

   ```bash
   git clone https://github.com/naufalhafiy95-png/Case-Study-2--Compting.git
   ```

2. Open the project folder:

   ```bash
   cd Case-Study-2--Compting
   ```

3. Run the program:

   ```bash
   python main.py
   ```

**To run the tests:**

```bash
python -c "import main; main.test_is_valid_code(); main.test_calculate_total()"
```

## 7. Code structure and required programming elements

All program code is contained in `main.py` and is divided into three sections according to each member's responsibility.

| Required Element | Implementation | Location |
|---|---|---|
| Classes and Objects | `MenuItem`, `Order`, `Cafeteria` | `main.py` |
| Constructors | `__init__()` methods initialize object attributes | All three classes |
| Attributes and Methods | Store menu information, customer orders, stock, and cafeteria data | `MenuItem`, `Order`, `Cafeteria` |
| Class Interaction | `Order` uses `MenuItem` objects, while `Cafeteria` manages menu items and orders | `Order.add_item()`, `Cafeteria.add_menu_item()`, `Cafeteria.save_order()` |
| List | Stores menu items, orders, and ordered item pairs | `Cafeteria.__init__()`, `Order.__init__()` |
| Tuple | Stores each ordered item together with its quantity | `Order.items` |
| Dictionary | Stores discount codes and their discount rates | `DISCOUNTS` |
| Selection (`if/elif/else`) | Handles stock conditions, input validation, and discount calculations | `show_menu()`, `take_order()`, `calculate_total()` |
| Selection (`match/case`) | Handles the main menu choices: show menu, place order, and exit | `main()` |
| For Loop | Iterates through menu items and ordered items | `show_menu()`, `calculate_total()`, `print_receipt()`, `Cafeteria.find_item()` |
| While Loop | Repeats the main menu and validates user input | `main()`, `get_int()`, `take_order()` |
| Functions with Parameters and Return Values | Validates discount codes, calculates totals, finds menu items, and validates input | `calculate_total()`, `is_valid_code()`, `find_item()`, `get_int()` |
| Input Validation | Checks customer names, menu selections, quantities, and discount codes | `get_int()`, `take_order()`, `MenuItem.__init__()`, `Order.__init__()` |
| Testing | Uses assertions to verify discount validation and calculations | `test_is_valid_code()`, `test_calculate_total()` |

## 8. Example receipt

```text
========== RECEIPT ==========
Customer: Budi
-----------------------------
3 x Mie Ayam          Rp45.000
-----------------------------
Subtotal : Rp45.000
Discount : -Rp4.500 (MABA10)
TOTAL    : Rp40.500
=============================
```

## 9. Project files

| File | Description |
|---|---|
| `main.py` | Contains all classes, functions, program logic, user interface, and tests. |
| `README.md` | Project description, setup instructions, and code structure. |
| `CONTRIBUTIONS.md` | Documents each group member's contributions. |

## 10. Contributions

- **Member A:** Data management and class implementation.
- **Member B:** Program logic, discount system, calculations, and testing.
- **Member C:** User interface, input validation, menu selection, and receipt formatting.

For more details, see [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
