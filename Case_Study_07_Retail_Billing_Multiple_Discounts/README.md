# Case Study 07: Retail Billing with Multiple Discount Rules

> **Syllabus Focus:** Variables, Conditionals, Loops, String Formatting, Lists, Tuples, Unpacking

---

## 1. Problem Statement
Create a Retail Billing system that processes multiple purchased products, quantities, and category-specific tax rates, applies tiered cart-threshold and loyalty discounts subject to a maximum concession cap, and generates a clean itemized tax invoice.

## 2. Objectives
- Map product categories (Grocery, Clothing, Electronics, Books, General) to specific GST tax rates.
- Compute tiered threshold discounts plus loyalty member bonus discounts.
- Enforce a strict maximum concession limit (Rs. 2,500.00) on total discounts.
- Proportionally distribute effective discount across items before calculating category tax and net total.

## 3. Assumptions
- Tax rates: Grocery 5%, Clothing 12%, Electronics 18%, Books 0%, General 10%.
- Threshold discounts on gross subtotal: >=10,000 (15%), >=5,000 (10%), >=2,000 (5%), else 0%.
- Loyalty members receive an additional 5% discount; total concession is capped at Rs. 2,500.00.
- Items with non-positive quantity or negative price are skipped with a warning.

## 4. Algorithm
1. Start and read customer name, loyalty membership status (Y/N), and item count N.
2. Loop N times to read item name, category, quantity, and unit price; skip invalid entries and assign category tax rate.
3. Accumulate `gross_subtotal` across all valid cart item tuples.
4. Determine threshold discount rate and loyalty bonus rate; compute `raw_discount` and clamp it to `max_concession_cap` (Rs. 2,500).
5. Compute effective discount ratio and iterate through `cart_items` to calculate per-item discount, taxable amount, category tax, and net line total.
6. Print the formatted itemized tax invoice and final payable summary, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read customer details and N products/]
    B --> C[Validate items, map category GST, store tuples]
    C --> D[Compute gross subtotal and discount rates]
    D --> E{Raw discount > Rs. 2500?}
    E -- Yes --> F[Cap discount at Rs. 2500.00]
    E -- No --> G[Use calculated discount]
    F --> H[Apply proportional discount and category tax per item]
    G --> H
    H --> I[/Print itemized tax invoice & net payable/]
    I --> J([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT customer_name, is_member, num_items
  SET max_cap = 2500.0, cart_items = []
  FOR i = 1 TO num_items DO
    INPUT name, category, qty, unit_price
    IF qty <= 0 OR unit_price < 0 THEN CONTINUE
    ASSIGN tax_rate BASED ON category
    APPEND (name, category, qty, unit_price, qty * unit_price, tax_rate) TO cart_items
  END FOR

  COMPUTE gross_subtotal = SUM(line_subtotal)
  ASSIGN threshold_rate BASED ON gross_subtotal
  SET member_rate = 0.05 IF is_member == 'Y' ELSE 0.0
  SET raw_discount = gross_subtotal * (threshold_rate + member_rate)
  SET final_discount = MIN(raw_discount, max_cap)
  COMPUTE per-item proportional discount, tax, and grand_total
  PRINT itemized invoice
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
| TC01 | High-value cart hitting maximum concession cap | Priya Kulkarni (Y), Rs. 14,550 gross subtotal | 20% raw discount (Rs. 2910) capped at Rs. 2500; itemized GST computed | Verified (Pass) |
| TC02 | Mid-tier cart without loyalty membership | Arjun Mehta (N), Rs. 5,700 gross subtotal | 10% threshold discount (Rs. 570) applied; no cap triggered | Verified (Pass) |
| TC03 | Small cart below threshold + invalid zero-qty item | Neha Kapoor (Y), 3 entries (1 qty=0 skipped) | Invalid item skipped; 5% loyalty discount applied on Rs. 1180 | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: High-Value Cart Hitting Maximum Concession Cap

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Mid-Tier Cart Without Loyalty Membership

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Small Cart Below Discount Threshold + Invalid Item Skip

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Retail Billing solution handles multi-category taxation, stacked threshold and loyalty discounts, and strict maximum concession enforcement cleanly using tuple lists and structured loops.
