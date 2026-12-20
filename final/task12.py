"""
Task 12 – Bank Transfer:
Write transfer(accounts, sender, receiver, amount), where accounts maps names to balances. Return the
first message that applies, checked in this order:
1. amount is not positive: "Amount must be positive"
2. sender or receiver does not exist: "Unknown account"
3. sender and receiver are the same: "Cannot transfer to the same account"
4. the sender does not have enough money: "Insufficient balance"
5. otherwise update both balances and return "Transfer completed"
The dictionary must not change if the transfer fails.

Expected output:
Transfer completed
Insufficient balance
Unknown account
Cannot transfer to the same account
Amount must be positive
Balances: {'Ada': 300, 'Mert': 300}
"""

def transfer(accounts, sender, receiver, amount):
    # TODO: write your solution here
    if sender == receiver:
        return "Cannot transfer to the same account"
    elif sender not in accounts or receiver not in accounts:
        return "Unkown account"
    elif amount < 0:
        return "Amount must be positive"
    elif accounts[sender] < amount:
        return "Insufficient balance"
    accounts[sender] -= amount
    accounts[receiver] += amount
    return "Transfer completed"



accounts = {"Ada": 500, "Mert": 100}
print(transfer(accounts, "Ada", "Mert", 200))
print(transfer(accounts, "Mert", "Ada", 900))
print(transfer(accounts, "Ada", "Ece", 50))
print(transfer(accounts, "Ada", "Ada", 50))
print(transfer(accounts, "Ada", "Mert", 0))
print("Balances:", accounts)
