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
    pass


menu = {"soup": 60, "kebab": 180, "ayran": 25}
restaurant_bill(menu, [("soup", 2), ("kebab", 1), ("pizza", 1), ("ayran", 3), ("soup", -1)])
