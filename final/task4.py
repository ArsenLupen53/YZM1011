"""
Task 4 – Temperature Report:
Given a list of daily temperatures, return a tuple with four values:
1. the average of the valid temperatures, rounded to 2 decimals
2. the highest valid temperature
3. the lowest valid temperature
4. the number of valid days that are warmer than the average
A temperature is valid if it is between -50 and 60 (both included). Return None if nothing is valid.

Expected output:
(19.0, 25, 12, 2)
(-5.0, 0, -10, 1)
None
"""

def analyze_temperatures(temps):
    # TODO: write your solution here
    pass


print(analyze_temperatures([12, 18, 25, 999, 21]))
print(analyze_temperatures([-5, -10, 0]))
print(analyze_temperatures([100, -80]))
