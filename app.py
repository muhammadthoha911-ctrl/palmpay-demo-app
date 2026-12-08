# DEMO ONLY - LEARNING APP - NO REAL MONEY
# This is not Palmpay. This is a demo for learning coding.

balance = 500000
print("=== PENTAGON DEMO BANK ===")
print("DEMO ONLY - NO REAL MONEY")

name = input("Enter recipient name: ")
account = input("Enter account number (demo only): ")
amount = float(input("Enter amount: "))

if amount > balance:
    print("Not enough demo balance!")
else:
    balance -= amount
    print("\n--- DEMO RECEIPT ---")
    print(f"Recipient: {name}")
    print(f"Account: {account}")
    print(f"Amount: N{amount}")
    print(f"New Balance: N{balance}")
    print("Status: DEMO SUCCESSFUL")
    print("SIMULATION ONLY - NO MONEY SENT")
    print("--------------------")
