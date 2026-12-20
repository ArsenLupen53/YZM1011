"""
Task 7 – Star Diamond:
Write diamond(n) that prints a centred diamond. The rows grow from 1 star to 2*n-1 stars, then shrink
back to 1 star, so there are 2*n-1 rows in total. Do not print spaces after the stars.
Hint: start from the pyramid(n) exercise of week 5, then add a second loop that counts down.

Expected output:
  *
 ***
*****
 ***
  *
"""

def diamond(n):
    # TODO: write your solution here
    for i in range(1,n+1):
        row =" " * (n-i)
        row+= "*"*(2*i-1)
        print(row)
    for i in range(n-1,0,-1):
        row =" "*(n-i)
        row+= "*"*(2*i-1)
        print(row)
    pass


diamond(5)
