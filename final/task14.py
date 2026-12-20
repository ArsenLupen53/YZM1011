"""
Task 14 – Sales with pandas:
Given a DataFrame with the columns city and amount, write sales_summary(df):
1. return "missing columns" if city or amount is not a column
2. remove the rows where amount is missing or negative
3. return a DataFrame with the count, sum and mean of amount for each city
Hint: use dropna, a filter, groupby and agg, as in the week 6 exercises.

Expected output:
        count    sum   mean
city                       
Ankara      1  250.0  250.0
Bursa       1   80.0   80.0
Izmir       2  400.0  200.0
missing columns
"""

import pandas as pd


def sales_summary(df):
    # TODO: write your solution here
    pass


df = pd.DataFrame({"city": ["Izmir", "Ankara", "Izmir", "Ankara", "Izmir", "Bursa"],
                   "amount": [100, 250, None, -40, 300, 80]})
print(sales_summary(df))
print(sales_summary(pd.DataFrame({"city": ["Izmir"]})))
