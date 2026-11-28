# Case Study 02: Progressive Electricity Billing

> **Syllabus Focus:** Variables, Arithmetic Operators, Slab Conditionals, Loops, Lists, Tuples, Unpacking

---

## 1. Problem Statement
Develop a Progressive Electricity Billing system that computes monthly household electricity bills using multi-tier consumption slabs, fixed meter charges, high-consumption surcharges, and optional solar/early-payment rebates. The system must compare bills across multiple months, compute consumption statistics, and flag unusual month-over-month bill spikes.

## 2. Objectives
- Compute progressive slab-based energy charges across four consumption tiers.
- Apply fixed meter charges, >400 kWh surcharges, and conditional 5% rebates.
- Store monthly records as tuples and unpack them to generate a formatted statement.
- Identify highest/lowest billing months, averages, and unusual month-over-month increases (>30%).

## 3. Assumptions
- Tariff slabs: 0–100 kWh @ Rs. 3.50, 101–250 kWh @ Rs. 5.00, 251–500 kWh @ Rs. 6.50, >500 kWh @ Rs. 8.00.
- Fixed monthly meter charge is Rs. 120.00.
- A 10% surcharge applies to energy charge when consumption exceeds 400 kWh.
- Eligible households receive a 5% rebate on subtotal; negative unit inputs are clamped to 0.

## 4. Algorithm
1. Start and read Household/Meter ID and number of billing months M.
2. For each month, read month label, units consumed, and rebate eligibility flag (Y/N); clamp negative units to 0.
3. Calculate slab-wise energy charge using `if/elif/else` brackets.
4. Add 10% surcharge if units > 400, add Rs. 120 fixed charge, subtract 5% rebate if eligible, and store tuple in `monthly_records`.
5. Iterate through `monthly_records` to print the tabular statement and compute totals, averages, minimum, and maximum bills.
6. Compare consecutive months in a loop; flag any increase greater than 30% as an unusual spike, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read Household ID and M months/]
    B --> C[/Read month name, units, and rebate flag/]
    C --> D[Compute progressive slab energy charge & surcharge]
    D --> E{Rebate eligible?}
    E -- Yes --> F[Apply 5% rebate to subtotal]
    E -- No --> G[Keep subtotal as net bill]
    F --> H[Store tuple and compare consecutive months]
    G --> H
    H --> I[/Print statement, averages & >30% spike alerts/]
    I --> J([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT household_id, num_months
  SET fixed_charge = 120.0, monthly_records = []

  FOR i = 1 TO num_months DO
    INPUT month_name, units, rebate_flag
    IF units < 0 THEN SET units = 0
    COMPUTE energy_charge USING progressive slabs
    SET surcharge = (energy_charge * 0.10) IF units > 400 ELSE 0
    SET subtotal = energy_charge + fixed_charge + surcharge
    SET rebate = (subtotal * 0.05) IF rebate_flag == 'Y' ELSE 0
    SET net_bill = subtotal - rebate
    APPEND (month_name, units, energy_charge, surcharge, rebate, net_bill) TO monthly_records
  END FOR

  COMPUTE total, average, min, max FROM monthly_records
  FOR idx = 1 TO num_months - 1 DO
    COMPUTE pct_change = ((curr_bill - prev_bill) / prev_bill) * 100
    IF pct_change > 30 THEN PRINT spike alert
  END FOR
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
| TC01 | 4-month billing with unusual spike detection | MTR-4092: 95 (Y), 180 (N), 450 (N), 520 (Y) | Detects Jan->Feb (+141.7%) and Feb->Mar (+165.43%) spike alerts | Verified (Pass) |
| TC02 | Consistent low usage within first slab | MTR-1104: 75 (Y), 82 (Y), 88 (Y) | All within Slab 1; no surcharge; no unusual increase alerts | Verified (Pass) |
| TC03 | Negative unit guard and high consumption | MTR-7781: -15 (N), 250 (N), 610 (N) | Clamps -15 to 0 (Rs. 120 fixed); applies 10% surcharge on 610 kWh | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: 4-Month Consumption with Unusual Spike Detection

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Consistent Low Usage Within First Slab

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Zero/Negative Units Guard & High Consumption

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Progressive Electricity Billing analyzer accurately calculates tiered electricity tariffs, surcharges, and rebates while providing clear multi-month trend statistics and automated >30% spike detection.
