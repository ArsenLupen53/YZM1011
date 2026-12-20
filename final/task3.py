"""
Task 3 – Validate a Password:
Return "valid", or the first rule that fails, checked in this order:
1. at least 8 characters ("too short")
2. no spaces ("contains space")
3. at least one digit ("no digit")
4. at least one uppercase letter ("no uppercase")
5. the first character is a letter ("must start with a letter")

Expected output:
Python2026 -> valid
Py1 -> too short
Python 2026 -> contains space
PythonExam -> no digit
python2026 -> no uppercase
1Python26 -> must start with a letter
"""

def check_password(password):
    # TODO: write your solution here
    if len(password) <8:
        return "too short"
    elif " " in password:
        return "contains space"
    elif any(c.isdigit() for c in password) == False:
        return "no digit"
    elif any(c.isupper() for c in password) == False:
        return "no uppercase"
    elif password[0].isalpha() == False:
        return "Must start with a letter"
    else:
        return "Valid"

    pass


for p in ["Python2026", "Py1", "Python 2026", "PythonExam", "python2026", "1Python26"]:
    print(p, "->", check_password(p))
