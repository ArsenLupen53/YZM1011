"""
Task 10 – Restaurant Bill:
Given a dictionary menu and a list of (item, quantity) tuples orders, print the cost of each item.
Print "<item>: not on the menu" for an unknown item and "<item>: invalid quantity" if the quantity is
not positive. Check the menu first. Then print the subtotal, the discount and the total. The discount is
10% of the subtotal if the subtotal is at least 300 TL, otherwise 0. Use 2 decimals for the last three.

Expected output:
soup: 120
kebab: 180
pizza: not on the menu
ayran: 75
soup: invalid quantity
Subtotal: 375.00
Discount: 37.50
Total: 337.50
"""

def restaurant_bill(menu, orders):
    # TODO: write your solution here
    total = 0
    for buy in orders:
        this = 0
        name,quantity = buy
        if name not in menu:
            print(f"{name}: not on the menu")
            continue
        elif quantity < 0:
            print(f"{name}: invalid quantity")
            continue
        this = quantity * menu[name]
        print(f"{name}: {this}")
        total += this
    discount = 0
    print(f"Subtotal: {total:.2f}")
    if total > 300:
        discount = total * 0.1
    print(f"Discount: {discount:.2f}")
    print(f"Total: {total-discount:.2f}")


menu = {"soup": 60, "kebab": 180, "ayran": 25}
restaurant_bill(menu, [("soup", 2), ("kebab", 1), ("pizza", 1), ("ayran", 3), ("soup", -1)])
