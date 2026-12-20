"""
Task 5 – Digit Statistics:
Given a non-negative integer n, return the number of its digits, its largest digit and how many of its
digits are even. Use a while loop and do not convert n to a string.
Hint: n % 10 gives the last digit and n // 10 drops it. Be careful with n = 0, which has one digit.

Expected output:
2026 -> (4, 6, 4)
90817 -> (5, 9, 2)
7 -> (1, 7, 0)
0 -> (1, 0, 1)
"""

def digit_stats(n):
    # TODO: write your solution here
    digits = []
    if n == 0:
        return 1,0,1
    while(n!=0):
        digits.append(n%10)
        n = n//10
    return len(digits),max(digits),sum(a%2==0 for a in digits)


for n in [2026, 90817, 7, 0]:
    print(n, "->", digit_stats(n))
