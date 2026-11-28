# Case Study 01: University Scholarship Allocation

> **Syllabus Focus:** Variables, Operators, Conditionals, Nested Lists, Tuples, Unpacking, Bubble Sort

---

## 1. Problem Statement
Design and implement a University Scholarship Allocation system that evaluates applicants across multiple subject marks, minimum subject-wise score thresholds, overall aggregate percentage, attendance percentage, and maximum annual family income limits. Eligible applicants must be classified into scholarship tiers, ranked deterministically, and tied scores must be resolved using predefined tie-breaking rules, while ineligible applicants are listed with all unmet criteria.

## 2. Objectives
- Collect multi-subject marks using nested lists and store applicant profiles as tuples.
- Validate subject-wise minimum marks, aggregate percentage, attendance, and family income criteria.
- Categorize eligible applicants into Merit-Full (100%), Merit-Half (50%), and Merit-Quarter (25%) tiers.
- Rank eligible students using multi-level deterministic tie-breaking via loops and tuple unpacking.
- Report detailed rejection reasons for every ineligible applicant.

## 3. Assumptions
- Each subject mark is scored on a 0–100 scale.
- Aggregate percentage is the unweighted arithmetic mean of all subjects.
- Scholarship tiers: >= 90% (Merit-Full 100%), >= 80% (Merit-Half 50%), >= 75% (Merit-Quarter 25%).
- Tie-breaking priority order: (1) Higher Aggregate %, (2) Higher Attendance %, (3) Lower Family Income, (4) Alphabetical Name.

## 4. Algorithm
1. Start the program and read subject count, subject names, and eligibility thresholds (subject min, aggregate min, attendance min, income max).
2. Read the number of applicants N and loop N times to collect registration ID, name, list of subject marks, attendance %, and income into a list of tuples.
3. For each applicant tuple, unpack fields and iterate over the marks list to check range (0–100), subject-wise minimum, and compute aggregate percentage.
4. Evaluate all eligibility rules; append qualifying candidates with their tier to `eligible_list`, otherwise record all failed reasons in `ineligible_list`.
5. Sort `eligible_list` using nested loops (bubble sort) and tuple unpacking according to the 4-level tie-breaking hierarchy.
6. Display the ranked scholarship table, ineligible applicant breakdown, and summary counts, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read subjects, thresholds, and N applicants/]
    B --> C[Unpack each applicant tuple and compute aggregate %]
    C --> D{All eligibility rules met?}
    D -- Yes --> E[Assign Merit Tier and add to eligible_list]
    D -- No --> F[Record unmet reasons in ineligible_list]
    E --> G[Sort eligible_list using 4-level tie-breaking rules]
    F --> G
    G --> H[/Display ranked list, ineligible report, and summary/]
    H --> I([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT num_subjects, subject_names[]
  INPUT min_sub_mark, min_agg_pct, min_att_pct, max_income
  INPUT num_applicants
  INITIALIZE applicants = [], eligible_list = [], ineligible_list = []

  FOR i = 1 TO num_applicants DO
    INPUT reg_no, name, marks[], attendance, income
    APPEND (reg_no, name, marks, attendance, income) TO applicants
  END FOR

  FOR EACH (reg_no, name, marks, attendance, income) IN applicants DO
    COMPUTE aggregate_pct = SUM(marks) / num_subjects
    CHECK valid_marks, subject_mins, aggregate_pct >= min_agg_pct,
          attendance >= min_att_pct, income <= max_income
    IF all criteria satisfied THEN
      ASSIGN tier BASED ON aggregate_pct
      APPEND (reg_no, name, aggregate_pct, attendance, income, tier) TO eligible_list
    ELSE
      APPEND (reg_no, name, aggregate_pct, reasons) TO ineligible_list
    END IF
  END FOR

  SORT eligible_list BY (aggregate_pct DESC, attendance DESC, income ASC, name ASC)
  PRINT ranked eligible table, ineligible reasons, and summary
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
| TC01 | Standard mixed applicants with tie-breaking | 4 applicants (2 eligible tied at 90%, 2 ineligible) | Diya Nair Rank 1 (94% att), Aarav Rank 2 (91% att); 2 ineligible with reasons | Verified (Pass) |
| TC02 | Exact tie on aggregate & attendance broken by income | 3 applicants; Kiran & Ananya tied at 85% agg, 90% att | Ananya Rank 1 (lower income 280k), Kiran Rank 2 (450k), Vikram Rank 3 | Verified (Pass) |
| TC03 | No eligible applicants (multiple unmet criteria) | 2 applicants failing min mark/aggregate/income | Empty eligible table; both applicants listed with detailed rejection reasons | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Standard Mixed Applicants with Tie-Breaking

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Exact Tie on Aggregate & Attendance Broken by Income

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: No Eligible Applicants (Multiple Unmet Criteria)

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The University Scholarship Allocation system successfully automates multi-criteria applicant screening, tier assignment, and deterministic tie-breaking using strictly syllabus-compliant nested lists, tuples, unpacking, conditionals, and sorting loops.
