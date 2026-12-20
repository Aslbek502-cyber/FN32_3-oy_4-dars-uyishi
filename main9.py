def bank_account(balance, operation, amount):
    if operation == "deposit":
        a = balance + amount
        return a
    elif operation == "withdraw":
        if balance < amount:
            return "Mablag' yetarli emas"
        b = balance - amount
        return b

print(bank_account(1000, "deposit", 500))
print(bank_account(1000, "withdraw", 300))
print(bank_account(1000, "withdraw", 1500))