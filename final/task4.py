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
    temp = []
    for i in temps:
        if i<=60 and i>=-50:
            temp.append(i)

    if len(temp) == 0:
        return "None"
    else:
        a=[]
        a.append(max(temp))
        a.append(min(temp))
        a.append(sum(temp)/len(temp))
        a.append(sum(i>(sum(temp)/len(temp)) for i in temp))
    return tuple(a)


print(analyze_temperatures([12, 18, 25, 999, 21]))
print(analyze_temperatures([-5, -10, 0]))
print(analyze_temperatures([100, -80]))
