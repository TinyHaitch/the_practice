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
for transaction in transactions:
    ammount = transaction[1]
    if ammount == "deposit":
        print(transaction[2], transaction[0])
        # ** this will not work **
        total_deposit += transaction[2]
        total_deposit += transaction[2]

print(total_deposit)
