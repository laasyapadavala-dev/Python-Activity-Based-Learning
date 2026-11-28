# Case Study 13: ATM Transaction Sequence Simulation

> **Syllabus Focus:** Variables, Conditionals, Loops, Lists, Tuples, Tuple Unpacking

---

## 1. Problem Statement
Simulate an ATM transaction processor that accepts a sequence of deposits and withdrawals, maintains a live account balance, enforces per-transaction withdrawal limits, daily withdrawal caps, and minimum balance rules, rejects invalid operations with reasons, and outputs an itemized ledger and summary.

## 2. Objectives
- Capture opening balance, withdrawal limits, minimum balance, and a sequence of transactions as tuples.
- Validate transaction types (`D`/`W`) and positive amounts.
- Enforce per-transaction limit, daily cumulative withdrawal limit, and minimum balance constraints.
- Maintain an immutable tuple audit log and print final account balance and transaction counts.

## 3. Assumptions
- Valid transaction codes are `D` (Deposit) and `W` (Withdrawal), case-insensitive.
- Rejected transactions do not alter account balance or daily withdrawal totals.
- All transactions in a single run belong to one simulated banking day.

## 4. Algorithm
1. Start and read account holder name, opening balance, per-transaction limit, daily limit, minimum balance, and number of transactions N.
2. Read N transactions `(id, type, amount)` into `raw_txns`.
3. Initialize `daily_withdrawn = 0`, `total_deposited = 0`, counters, and `ledger = []`.
4. Loop over `raw_txns`: reject non-positive amounts or invalid types; credit deposits; for withdrawals check per-txn limit, daily limit, and minimum balance before debiting.
5. Append transaction outcome tuple `(id, type, amount, status, balance, reason)` to `ledger`.
6. Print the formatted transaction log and financial summary, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read account limits and N transactions/]
    B --> C[Read next transaction tuple]
    C --> D{Valid type & amount > 0?}
    D -- No --> E[Reject transaction with reason]
    D -- Yes --> F{Deposit or Withdrawal?}
    F -- Deposit --> G[Credit balance and log ACCEPTED]
    F -- Withdrawal --> H{Within txn, daily & min-bal limits?}
    H -- Yes --> I[Debit balance, update daily total, log ACCEPTED]
    H -- No --> E
    E --> J[/Print audit ledger and closing summary/]
    G --> J
    I --> J
    J --> K([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT holder, balance, per_txn_limit, daily_limit, min_balance, N
  READ N transactions INTO raw_txns[]
  FOR EACH (t_id, t_type, amt) IN raw_txns DO
    IF amt <= 0 THEN REJECT("Non-positive amount")
    ELSE IF t_type == 'D' THEN
      balance = balance + amt; ACCEPT("Deposit credited")
    ELSE IF t_type == 'W' THEN
      IF amt > per_txn_limit THEN REJECT("Per-txn limit exceeded")
      ELSE IF daily_withdrawn + amt > daily_limit THEN REJECT("Daily limit exceeded")
      ELSE IF balance - amt < min_balance THEN REJECT("Below min balance")
      ELSE balance = balance - amt; daily_withdrawn += amt; ACCEPT("Cash dispensed")
    ELSE REJECT("Invalid type")
    APPEND (t_id, t_type, amt, status, balance, reason) TO ledger
  END FOR
  PRINT ledger and summary
END
```

## 7. Python Source Code
- **Implementation File:** [`solution.py`](./solution.py)
- **Syllabus Compliance:** Verified strictly using only variables, basic data types, operators, conditional statements, loops, strings, pattern generation, lists, nested lists, tuples, tuple operations, and tuple unpacking (no `def`, `dict`, `set`, `class`, `import`, `try/except`, or comprehensions).

### Run Locally
```bash
python solution.py
```

## 8. Test Cases

| Test ID | Scenario | Input Summary | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC01 | Mixed deposits, valid withdrawals, and limit rejections | Open 25000, limits 15k/30k/1k; 6 txns | Accepts D 5000 & W 12000 & W 14000; rejects 18k (per-txn), 5k (daily), X | Verified (Pass) |
| TC02 | Minimum balance violation & negative amount rejection | Open 5000, min bal 2000; W 3500, W -200, W 2500, D 1500 | Rejects 3500 (min bal) and -200; accepts W 2500 and D 1500 -> Bal 4000 | Verified (Pass) |
| TC03 | All-valid sequence reaching exact minimum balance | Open 10000, min bal 1000; D 2000, W 6000, W 5000 | 0 rejections; closing balance exactly Rs. 1000.0 | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Mixed Deposits, Valid Withdrawals, and Limit Rejections

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Minimum Balance Violation & Negative Amount Rejection

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: All Valid Sequence Reaching Exact Minimum Balance

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The ATM Transaction Simulator reliably enforces banking rules, tracks cumulative withdrawal limits, rejects invalid operations with transparent reasons, and produces a complete audit trail.
