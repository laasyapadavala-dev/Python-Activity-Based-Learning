# Case Study 48: Tuple-Based Employee Shift Conflict Detection

> **Syllabus Focus:** Tuples, Tuple Operations, Tuple Concatenation, Unpacking, String Slicing, Pairwise Loops

---

## 1. Problem Statement
Develop a Tuple-Based Employee Shift Conflict Detection system that models employee shift assignments as tuples, parses and validates 24-hour `HH:MM` time intervals, detects overlapping shifts on the same day for the same employee, calculates overlap duration, and summarizes conflicted vs. conflict-free employees.

## 2. Objectives
- Construct shift records using tuples and tuple concatenation (`+`).
- Parse `HH:MM` strings into integer minutes using string slicing without importing `datetime`.
- Validate time format and ensure `end_time > start_time`.
- Detect pairwise interval overlaps (`start1 < end2 and start2 < end1`) via tuple unpacking.

## 3. Assumptions
- Shift times use 24-hour `HH:MM` format (`00:00` to `24:00`).
- Back-to-back shifts sharing an exact boundary (e.g., `08:00-12:00` and `12:00-17:00`) are valid and not overlapping.
- Day comparisons are case-insensitive (e.g., `Mon` matches `mon`).

## 4. Algorithm
1. Start and read the total number of shift assignments N.
2. For each assignment, read employee ID, name, day, start time, end time, and department.
3. Validate `HH:MM` format using string slicing and `.isdigit()`, convert to minutes, and verify `end_min > start_min`.
4. Build valid shift records using tuple concatenation (`base_tuple + time_tuple`); record invalid entries separately.
5. Compare all pairs `(i, j)` with `i < j`: if same employee ID and same day and `s1 < e2 and s2 < e1`, record conflict and overlap minutes.
6. Print invalid shifts, conflict table, conflicted employees, and conflict-free employees, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read N shift assignment inputs/]
    B --> C{Valid HH:MM & end > start?}
    C -- No --> D[Add entry to invalid_shifts]
    C -- Yes --> E[Concatenate and store shift tuple]
    D --> F[Pairwise compare shifts via tuple unpacking]
    E --> F
    F --> G{Same emp, same day & s1 < e2 and s2 < e1?}
    G -- Yes --> H[Compute overlap minutes & record conflict]
    G -- No --> I[No conflict for pair]
    H --> J[/Print conflict table & employee summary/]
    I --> J
    J --> K([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT num_shifts
  INITIALIZE shifts = [], invalid_shifts = [], conflicts = []
  FOR i = 1 TO num_shifts DO
    INPUT emp_id, emp_name, day, start_str, end_str, dept
    VALIDATE HH:MM format and convert to start_min, end_min
    IF invalid OR end_min <= start_min THEN APPEND TO invalid_shifts
    ELSE APPEND (emp_id, emp_name, day) + (start_str, end_str, start_min, end_min, dept) TO shifts
  END FOR

  FOR i = 0 TO LEN(shifts)-1 DO
    FOR j = i+1 TO LEN(shifts)-1 DO
      UNPACK shifts[i] and shifts[j]
      IF emp1 == emp2 AND day1 == day2 AND s1 < e2 AND s2 < e1 THEN
        COMPUTE overlap_mins = MIN(e1, e2) - MAX(s1, s2)
        APPEND conflict tuple TO conflicts
      END IF
    END FOR
  END FOR
  PRINT validation report, conflicts, and employee summary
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
| TC01 | Overlapping, back-to-back, and clean shifts | Arjun (overlap), Bhavna (08-12 & 12-17), Chetan | Detects Arjun 60-min conflict; Bhavna & Chetan conflict-free | Verified (Pass) |
| TC02 | Invalid time formats & multiple conflicts for one employee | Deepa (3 overlapping Wed shifts), Eshan (19-17), Farah (25:00) | Flags Eshan & Farah invalid; detects all 3 pairwise overlaps for Deepa | Verified (Pass) |
| TC03 | Zero conflicts across multiple days | Gopal (Mon & Tue), Hema (Mon) | 0 conflicts; all employees listed conflict-free | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Overlapping Shifts, Back-to-Back Shifts, and Clean Employees

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Invalid Time Formats & Multiple Conflicts for Same Employee

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Zero Conflicts Across Multiple Days

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Employee Shift Conflict Detection system demonstrates immutable tuple representation, tuple concatenation, unpacking, manual time parsing, and exact interval-overlap detection.
