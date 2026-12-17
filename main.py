# ===== MEMBER A =====

class MenuItem:
    """Represents a single food or drink item on the cafeteria menu."""
     
    def __init__(self, item_id, name, price, stock):
        # TODO (A): store item_id, name, price, stock
        if not str(name).strip():
            raise ValueError("Item name cannot be empty.")
        if price < 0:
            raise ValueError("Item price cannot be negative.")
        if stock < 0:
            raise ValueError("Initial stock cannot be negative.")

        self.item_id = item_id
        self.name = str(name).strip()
        self.price = price
        self.stock = stock

    def is_available(self, quantity=1):
        """Checks whether enough stock is available for the requested quantity."""
        return quantity > 0 and self.stock >= quantity

    def reduce_stock(self, quantity):
        """Deducts stock when an item is added to a customer's order."""
        if not self.is_available(quantity):
            raise ValueError(f"Insufficient stock for '{self.name}' (remaining: {self.stock}).")
        self.stock -= quantity


class Order:
    """Represents a customer's order containing a list of (MenuItem, quantity) pairs."""

    def __init__(self, customer):
        # TODO (A): store customer and items = [] (list of (MenuItem, quantity))
        if not str(customer).strip():
            raise ValueError("Customer name cannot be empty.")

        self.customer = str(customer).strip()
        # Use a list of tuples so each ordered item stays paired with its quantity
        self.items = []

    def add_item(self, item, quantity):
        # TODO (A): add (item, quantity) to items and reduce item.stock
        """Adds (item, quantity) to the order and reduces the item's available stock."""
        if quantity <= 0:
            raise ValueError("Order quantity must be greater than 0.")

        # Deduct stock first so an out-of-stock error stops the item from being added
        item.reduce_stock(quantity)

        # Merge quantities if the same item is ordered again to keep the receipt clean
        for index, (existing_item, existing_qty) in enumerate(self.items):
            if existing_item.item_id == item.item_id:
                self.items[index] = (existing_item, existing_qty + quantity)
                return

        self.items.append((item, quantity))

    def get_total_items(self):
        """Returns the total number of item units in this order."""
        total = 0
        for _, quantity in self.items:
            total += quantity
        return total


class Cafeteria:
    """Manages the cafeteria menu and stores completed customer orders."""

    def __init__(self, name):
        # TODO (A): store name, menu = [] (list of MenuItem), orders = [] (list of Order)
        self.name = str(name).strip()
        # Lists allow dynamic growth as new menu items and orders are recorded
        self.menu = []
        self.orders = []

    def add_menu_item(self, item):
        # TODO (A): add item to menu
        """Adds a new MenuItem object to the cafeteria menu."""
        if self.find_item(item.item_id) is not None:
            raise ValueError(f"Menu item ID '{item.item_id}' already exists.")
        self.menu.append(item)

    def find_item(self, item_id):
        # TODO (A): return the item in menu with this item_id, or None
        """Finds and returns the MenuItem matching item_id, or None if not found."""
        for item in self.menu:
            if item.item_id == item_id:
                return item
        return None

    def save_order(self, order):
        # TODO (A): add order to orders
        """Appends a completed Order object to the orders history list."""
        self.orders.append(order)


# ===== MEMBER B =====

# TODO (B): fill in discount codes, e.g. {"MABA10": 0.10}
DISCOUNTS = {
    "MABA10": 0.10
}


def is_valid_code(code):
    # TODO (B): return True if code is in DISCOUNTS, else False

    """Checks whether the discount code is valid."""

    code = str(code).strip().upper()

    return code in DISCOUNTS


def calculate_total(order, code):
    # TODO (B): calculate subtotal, discount, total -> return all three

    """Calculates subtotal, discount, and final payment."""

    subtotal = 0

    for item, quantity in order.items:
        subtotal += item.price * quantity

    code = str(code).strip().upper()

    if code:
        if not is_valid_code(code):
            raise ValueError("Invalid discount code.")

        discount_rate = DISCOUNTS[code]
    else:
        discount_rate = 0

    discount = round(subtotal * discount_rate)
    total = subtotal - discount

    return subtotal, discount, total


def test_is_valid_code():
    # TODO (B): test is_valid_code with assert (valid code, invalid code, empty code)

    """Tests valid, invalid, and empty discount codes."""

    assert is_valid_code("MABA10") == True
    assert is_valid_code("maba10") == True
    assert is_valid_code("WRONG") == False
    assert is_valid_code("") == False

    print("is_valid_code tests passed!")


def test_calculate_total():
    # TODO (B): test calculate_total with assert (with code, without code, invalid code)

    """Tests order calculations with valid, empty, and invalid codes."""

    # Create sample menu items
    item1 = MenuItem(1, "Mie Ayam", 15000, 10)
    item2 = MenuItem(2, "Iced Tea", 5000, 10)

    # Create sample order
    order = Order("Budi")

    order.add_item(item1, 3)
    order.add_item(item2, 2)

    # Test with discount code
    subtotal, discount, total = calculate_total(order, "MABA10")

    assert subtotal == 55000
    assert discount == 5500
    assert total == 49500

    # Test without discount code
    subtotal, discount, total = calculate_total(order, "")

    assert subtotal == 55000
    assert discount == 0
    assert total == 55000

    # Test invalid discount code
    try:
        calculate_total(order, "WRONG")
        assert False, "Invalid discount code should raise ValueError."

    except ValueError:
        pass

    print("calculate_total tests passed!")


# ===== MEMBER C =====

def get_int(prompt, low, high):
    # TODO (C): ask for a number until valid (low-high), return int
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("  Please enter a number.")
        elif int(text) < low or int(text) > high:
            print(f"  Number must be between {low} and {high}.")
        else:
            return int(text)


def rupiah(amount):
    # TODO (C): 15000 -> "Rp15.000"
    return "Rp" + f"{amount:,}".replace(",", ".")


def show_menu(cafeteria):
    # TODO (C): print number, name, price, stock of each item in cafeteria.menu
    print(f"\n--- {cafeteria.name} MENU ---")
    for item in cafeteria.menu:
        if item.stock == 0:
            stock = "SOLD OUT"
        else:
            stock = f"stock: {item.stock}"
        print(f"{item.item_id}. {item.name:<15} {rupiah(item.price):>10}   {stock}")


def take_order(cafeteria):
    # TODO (C): ask name, choose items + quantity (use cafeteria.find_item, order.add_item),
    #           ask discount code (use is_valid_code), call print_receipt,
    #           then cafeteria.save_order
    name = input("Customer name: ").strip()
    while name == "":
        print("  Name cannot be empty.")
        name = input("Customer name: ").strip()

    order = Order(name)

    while True:
        show_menu(cafeteria)
        item_id = get_int("Choose item number (0 = done): ", 0, len(cafeteria.menu))
        if item_id == 0:
            break

        item = cafeteria.find_item(item_id)
        if item is None:
            print("  Item not found.")
            continue
        if not item.is_available():
            print(f"  Sorry, {item.name} is sold out.")
            continue

        # Limit the quantity to the stock left, so add_item never fails
        quantity = get_int(f"Quantity (1-{item.stock}): ", 1, item.stock)
        order.add_item(item, quantity)
        print(f"  Added {quantity} x {item.name}.")

    if len(order.items) == 0:
        print("  No items chosen. Order cancelled.")
        return

    code = input("Discount code (press Enter to skip): ").strip()
    # calculate_total raises an error for a wrong code, so replace it with ""
    if code != "" and not is_valid_code(code):
        print("  Invalid code, no discount applied.")
        code = ""

    print_receipt(order, code)
    cafeteria.save_order(order)
    print("  Order saved. Thank you!")


def print_receipt(order, code):
    # TODO (C): print items, subtotal, discount, total (use calculate_total)
    subtotal, discount, total = calculate_total(order, code)

    print("\n========== RECEIPT ==========")
    print("Customer:", order.customer)
    print("-----------------------------")
    for item, quantity in order.items:
        print(f"{quantity} x {item.name:<15} {rupiah(item.price * quantity):>10}")
    print("-----------------------------")
    print(f"Subtotal : {rupiah(subtotal)}")
    if discount > 0:
        print(f"Discount : -{rupiah(discount)} ({code.upper()})")
    print(f"TOTAL    : {rupiah(total)}")
    print("=============================")


def main():
    # TODO (C): create Cafeteria, add menu items, loop main menu (1 show, 2 order, 0 exit)
    cafeteria = Cafeteria("Kantin Teknik")
    cafeteria.add_menu_item(MenuItem(1, "Nasi Goreng", 18000, 20))
    cafeteria.add_menu_item(MenuItem(2, "Mie Ayam", 15000, 10))
    cafeteria.add_menu_item(MenuItem(3, "Es Teh", 5000, 30))
    cafeteria.add_menu_item(MenuItem(4, "Pisang Goreng", 8000, 0))

    while True:
        print("\n=== CAMPUS CAFETERIA ===")
        print("1. Show menu")
        print("2. Place order")
        print("0. Exit")
        choice = get_int("Choose: ", 0, 2)

        match choice:
            case 1:
                show_menu(cafeteria)
            case 2:
                take_order(cafeteria)
            case 0:
                print("Goodbye!")
                break


if __name__ == "__main__":
    main()
