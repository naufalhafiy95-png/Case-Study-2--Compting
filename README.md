# Case-Study-2--Compting
# Case Study 2 – Campus Cafeteria Ordering

A simple command-line program for a campus cafeteria. Customers can see the
menu, order food, use a discount code, and get a receipt.

## How to run

Requires Python 3. No extra libraries needed.

```bash
python main.py
```

## Features

| Option | What it does |
|---|---|
| 1. Show menu | Shows each item with its price and stock |
| 2. Place order | Choose items and quantities, enter a discount code, then see the receipt |
| 0. Exit | Closes the program |

Discount code for testing: `MABA10` (10% off).

## Input validation

The program does not crash on bad input. It asks again when:

- a number is expected but the user types letters
- a number is outside the allowed range (menu option, item number, quantity)
- the customer name is empty
- the quantity is more than the stock

It also tells the user when an item is sold out or a discount code is invalid.

## Code structure

Everything is in `main.py`, split into three sections:

| Section | Contents | Author |
|---|---|---|
| Member A | Classes `MenuItem` and `Order` | Member A |
| Member B | `calculate_total` and discount codes | Member B |
| Member C | Input validation, menu, receipt, `main()` | Member C |

See `CONTRIBUTIONS.md` for details.

## Example receipt

```
======== RECEIPT ========
Customer: Budi
3 x Mie Ayam          Rp45.000
-------------------------
Subtotal: Rp45.000
Discount: Rp4.500
TOTAL   : Rp40.500
=========================
```
