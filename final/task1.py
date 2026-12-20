"""
Task 1 – Divisibility Label:
Given an integer n, return "both" if it is divisible by 3 and 5, "three" if only by 3, "five" if only
by 5, and "none" otherwise. Add " (negative)" to the end of the result if n is below zero.

Expected output:
15 -> both
9 -> three
-10 -> five (negative)
7 -> none
0 -> both
"""

def label_number(n):
    # TODO: write your solution here
    if n%3==0 and n%5==0:
        return "both"
    elif n%3==0:
        return "three"
    elif n%5==5:
        return "five"
    elif n<0:
        return "negative"
    else:
        "none"
    pass


for n in [15, 9, -10, 7, 0]:
    print(n, "->", label_number(n))
