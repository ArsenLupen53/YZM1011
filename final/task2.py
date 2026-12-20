"""
Task 2 – Electricity Bill:
Given the consumption in kWh, return the bill. The first 100 kWh cost 2 TL each, the next 150 kWh cost
3 TL each, and everything above 250 kWh costs 5 TL each. If the bill is over 1000 TL, add a 10% tax to
the whole bill. Return "invalid" for a negative input. Round the result to 2 decimals.
Hint: 120 kWh costs 100 * 2 + 20 * 3 = 260.

Expected output:
0 -> 0
80 -> 160
120 -> 260
250 -> 650
400 -> 1540.0
-3 -> invalid
"""

def electricity_bill(kwh):
    # TODO: write your solution here
    total=0
    if kwh<0:
        return "invalid"
    else:
        if kwh>250:
            total+=(kwh-250)*5
            kwh=250
        if kwh>100:
            total+=(kwh-100)*3
            kwh=100
        if kwh>0:
            total+=(kwh)*2
        if (total>1000):
            total*=1.10
    
    return f"{total:.2f}"


for k in [0, 80, 120, 250, 400, -3]:
    print(k, "->", electricity_bill(k))
