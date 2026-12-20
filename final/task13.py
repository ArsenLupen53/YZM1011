"""
Task 13 – Safe Calculator:
Given a string in the form "<number> <operator> <number>", separated by spaces, return the result as a
float. The operators are + - * and /. Use try/except and return:
- "invalid input" if there are not exactly three parts or a number cannot be converted
- "unknown operator" if the operator is not one of the four
- "cannot divide by zero" for a division by zero

Expected output:
10 / 4 -> 2.5
3 * 2.5 -> 7.5
7 - 9 -> -2.0
7 / 0 -> cannot divide by zero
x + 3 -> invalid input
8 + -> invalid input
2 ^ 3 -> unknown operator
"""

def calculate(expression):
    # TODO: write your solution here
    try:
        first,ope,second = expression.split()
        first = float(first)
        second = float(second)

    except:
        return "invalid input"

    if ope not in "*-+/":
        return "unknown operator"


    if ope =="+":
        return first + second
    elif ope =="-":
        return first - second
    elif ope=="*":
        return first * second
    elif ope=="/":
        try:
            return first / second
        except:
            return "cannot divide by zero"


for e in ["10 / 4", "3 * 2.5", "7 - 9", "7 / 0", "x + 3", "8 +", "2 ^ 3"]:
    print(e, "->", calculate(e))
