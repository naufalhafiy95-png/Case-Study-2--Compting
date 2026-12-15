# ===== MEMBER A =====

class MenuItem:
    def __init__(self, item_id, name, price, stock):
        # TODO (A): store item_id, name, price, stock
        pass


class Order:
    def __init__(self, customer):
        # TODO (A): store customer and items = [] (list of (MenuItem, quantity))
        pass

    def add_item(self, item, quantity):
        # TODO (A): add (item, quantity) to items and reduce item.stock
        pass


class Cafeteria:
    def __init__(self, name):
        # TODO (A): store name, menu = [] (list of MenuItem), orders = [] (list of Order)
        pass

    def add_menu_item(self, item):
        # TODO (A): add item to menu
        pass

    def find_item(self, item_id):
        # TODO (A): return the item in menu with this item_id, or None
        pass

    def save_order(self, order):
        # TODO (A): add order to orders
        pass


# ===== MEMBER B =====

# TODO (B): fill in discount codes, e.g. {"MABA10": 0.10}
DISCOUNTS = {}


def is_valid_code(code):
    # TODO (B): return True if code is in DISCOUNTS, else False
    pass


def calculate_total(order, code):
    # TODO (B): calculate subtotal, discount, total -> return all three
    pass


def test_is_valid_code():
    # TODO (B): test is_valid_code with assert (valid code, invalid code, empty code)
    pass


def test_calculate_total():
    # TODO (B): test calculate_total with assert (with code, without code, invalid code)
    pass


# ===== MEMBER C =====

def get_int(prompt, low, high):
    # TODO (C): ask for a number until valid (low-high), return int
    pass


def rupiah(amount):
    # TODO (C): 15000 -> "Rp15.000"
    pass


def show_menu(cafeteria):
    # TODO (C): print number, name, price, stock of each item in cafeteria.menu
    pass


def take_order(cafeteria):
    # TODO (C): ask name, choose items + quantity (use cafeteria.find_item, order.add_item),
    #           ask discount code (use is_valid_code), call print_receipt,
    #           then cafeteria.save_order
    pass


def print_receipt(order, code):
    # TODO (C): print items, subtotal, discount, total (use calculate_total)
    pass


def main():
    # TODO (C): create Cafeteria, add menu items, loop main menu (1 show, 2 order, 0 exit)
    pass


if __name__ == "__main__":
    main()
