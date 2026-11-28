# Case Study 13: ATM Transaction Sequence Simulation
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("           ATM TRANSACTION SEQUENCE SIMULATOR             ")
print("==========================================================")

account_holder = input("Enter Account Holder Name: ").strip()
balance = float(input("Enter Opening Balance (Rs.): "))
per_txn_limit = float(input("Enter Per-Transaction Withdrawal Limit (Rs.): "))
daily_limit = float(input("Enter Daily Withdrawal Limit (Rs.): "))
min_balance = float(input("Enter Minimum Required Balance (Rs.): "))

num_txns = int(input("Enter number of transactions in sequence: "))

raw_txns = []
for i in range(num_txns):
    print("\n--- Transaction " + str(i + 1) + " ---")
    t_type = input("Transaction Type (D = Deposit, W = Withdrawal): ").strip().upper()
    t_amount = float(input("Amount (Rs.): "))
    raw_txns.append((i + 1, t_type, t_amount))

opening_balance = balance
daily_withdrawn = 0.0
total_deposited = 0.0
accepted_deposits = 0
accepted_withdrawals = 0
rejected_count = 0

ledger = []

for txn in raw_txns:
    t_id, t_type, amount = txn
    status = "REJECTED"
    reason = ""

    if amount <= 0:
        reason = "Amount must be greater than zero"
    elif t_type == "D":
        balance = balance + amount
        total_deposited = total_deposited + amount
        accepted_deposits = accepted_deposits + 1
        status = "ACCEPTED"
        reason = "Deposit credited"
    elif t_type == "W":
        if amount > per_txn_limit:
            reason = "Exceeds per-transaction limit (Rs. " + str(round(per_txn_limit, 2)) + ")"
        elif daily_withdrawn + amount > daily_limit:
            reason = "Exceeds daily limit (Rs. " + str(round(daily_limit, 2)) + ")"
        elif balance - amount < min_balance:
            reason = "Breaches minimum balance (Rs. " + str(round(min_balance, 2)) + ")"
        else:
            balance = balance - amount
            daily_withdrawn = daily_withdrawn + amount
            accepted_withdrawals = accepted_withdrawals + 1
            status = "ACCEPTED"
            reason = "Cash dispensed"
    else:
        reason = "Invalid transaction type '" + t_type + "'"

    if status == "REJECTED":
        rejected_count = rejected_count + 1

    ledger.append((t_id, t_type, amount, status, balance, reason))

print("\n==========================================================================")
print("             ATM TRANSACTION LOG - ACCOUNT: " + account_holder)
print("==========================================================================")
print(f"{'Txn#':<6}{'Type':<7}{'Amount(Rs)':<13}{'Status':<11}{'Balance(Rs)':<14}{'Remarks'}")
print("-" * 74)

for entry in ledger:
    t_id, t_type, amt, status, bal_after, reason = entry
    print(f"{t_id:<6}{t_type:<7}{round(amt, 2):<13}{status:<11}{round(bal_after, 2):<14}{reason}")

print("-" * 74)
print("Opening Balance          : Rs. " + str(round(opening_balance, 2)))
print("Total Deposited          : Rs. " + str(round(total_deposited, 2)) + " (" + str(accepted_deposits) + " txns)")
print("Total Withdrawn          : Rs. " + str(round(daily_withdrawn, 2)) + " (" + str(accepted_withdrawals) + " txns)")
print("Rejected Transactions    : " + str(rejected_count))
print("Closing Balance          : Rs. " + str(round(balance, 2)))
print("Remaining Daily W/D Limit: Rs. " + str(round(daily_limit - daily_withdrawn, 2)))
print("==========================================================================")
