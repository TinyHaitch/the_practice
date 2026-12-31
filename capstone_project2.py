start_balance = 5000

transactions = [
    ["Mon", "deposit", 2000],
    ["Mon", "withdraw", 3000],
    ["Tue", "withdraw", 4500],
    ["Wed", "deposit", 1500],
    ["Wed", "withdraw", 2500],
    ["Thu", "withdraw", 3500],
    ["Thu", "withdraw", 1000],
    ["Fri", "deposit", 6000],
    ["Fri", "withdraw", 2000],
    ["Sat", "withdraw", 500],
]

total_deposit = 0
total_withdrawn = 0
total_rejected = 0
print("Starting Balance", start_balance)
for transaction in transactions:
    operation = transaction[1]
    if operation == "deposit":
        print("added", transaction[2])
        start_balance += transaction[2]
        total_deposit += transaction[2]
        print("total:", start_balance)
    if start_balance < transaction[2]:
        print("Not enough fund to remove",
              transaction[2], "from", start_balance)
        total_rejected += 1
        # start_balance += transaction[2]
    elif operation == "withdraw":
        print("removed", transaction[2])
        start_balance -= transaction[2]
        total_withdrawn += transaction[2]
        print("total:", start_balance)

print("final balance", start_balance)
print("total deposit:", total_deposit)
print("total withdrawn:", total_withdrawn)
print("total rejected:", total_rejected)
