# Case Study 12: Attendance Recovery Computation

> **Syllabus Focus:** Variables, Operators, Conditionals, While Loops, For Loops, Tuples, Unpacking

---

## 1. Problem Statement
Build an Attendance Recovery Computation system that evaluates a student's current attendance percentage, calculates the exact minimum consecutive classes required to reach an eligibility threshold (100% future attendance), and models multiple realistic future attendance percentage scenarios.

## 2. Objectives
- Validate attendance inputs (0 <= attended <= total > 0 and 0 < threshold <= 100).
- Calculate current attendance percentage and identify eligibility status or shortfall.
- Use `while` loops to find exact minimum consecutive classes needed for recovery or safe absence buffer.
- Evaluate user-defined future attendance scenarios and detect mathematically unreachable targets.

## 3. Assumptions
- Minimum consecutive classes assumes attending 100% of upcoming classes until target is met.
- If a scenario's future attendance rate is <= target threshold while currently below target, recovery is mathematically unreachable.
- Scenario simulation runs up to a horizon of 10,000 upcoming classes.

## 4. Algorithm
1. Start and read student name, attended classes A, conducted classes T, target percentage P, and scenario list.
2. Validate input constraints; if invalid, display error and stop.
3. Compute `current_pct = (A / T) * 100`.
4. If `current_pct >= P`, use a `while` loop to count safe future absences before dropping below P.
5. Otherwise, increment `k` in a `while` loop until `(A + k) / (T + k) * 100 >= P` to find consecutive classes needed.
6. For each scenario `(label, rate)` in `scenarios`, mark unreachable if `rate <= P`, else simulate upcoming classes until `proj_pct >= P` and print the table.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read attended, total, threshold & scenarios/]
    B --> C{Inputs valid?}
    C -- No --> D[/Display input validation error/] --> Z([End])
    C -- Yes --> E{current_pct >= threshold?}
    E -- Yes --> F[Compute safe absence buffer via while loop]
    E -- No --> G[Compute consecutive classes needed via while loop]
    F --> H[Simulate each future attendance scenario]
    G --> H
    H --> I[/Display recovery report and scenario table/]
    I --> Z
```

## 6. Pseudocode

```text
BEGIN
  INPUT student_name, attended, total, threshold, scenarios[]
  IF invalid inputs THEN PRINT error; STOP

  SET current_pct = (attended / total) * 100
  IF current_pct >= threshold THEN
    COMPUTE safe_absences USING WHILE loop
  ELSE
    SET k = 0
    WHILE ((attended + k) / (total + k)) * 100 < threshold DO
      SET k = k + 1
    END WHILE
  END IF

  FOR EACH (label, rate) IN scenarios DO
    IF current_pct < threshold AND rate <= threshold THEN
      REPORT "Unreachable"
    ELSE
      SIMULATE classes needed using WHILE loop
    END IF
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
| TC01 | Shortfall recovery across multiple scenarios | 42/70 (60%), target 75%; scenarios 100%, 90%, 70% | Needs 42 consecutive classes (100%); 70 classes at 90%; 70% marked Unreachable | Verified (Pass) |
| TC02 | Already eligible student with absence buffer | 68/80 (85%), target 75% | Reports ALREADY ELIGIBLE with buffer of 10 safe absences | Verified (Pass) |
| TC03 | Invalid input validation (attended > total) | 85/80, target 75% | Rejects invalid counts cleanly with validation error message | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Shortfall Recovery Across Multiple Future Scenarios

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Already Eligible Student with Absence Buffer

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Invalid Input Validation (Attended > Total)

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Attendance Recovery Computation tool uses iterative `while` simulation and scenario tuples to deliver exact recovery class counts, absence buffers, and feasibility checks.
