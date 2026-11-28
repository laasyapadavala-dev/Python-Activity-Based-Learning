# Case Study 42: Student Marks Matrix Analysis

> **Syllabus Focus:** Nested Lists (2D Matrix), Nested Loops, Conditionals, Tuples, Unpacking

---

## 1. Problem Statement
Build a Student Marks Matrix Analysis tool that stores student scores across multiple subjects in a 2D nested list, computes row-wise student totals, averages, highs, lows, and pass/fail status, computes column-wise subject statistics, identifies tied top performers, and detects subjects with low average performance.

## 2. Objectives
- Represent an M x N student-subject score table as a nested list (`marks_matrix`).
- Clamp out-of-range marks to `[0, 100]` during ingestion.
- Compute row-wise statistics (total, average, max, min, PASS/FAIL) via outer/inner loops.
- Compute column-wise statistics (subject total, average, max, min, pass count) and flag subjects below threshold.

## 3. Assumptions
- Each subject is graded out of 100; minimum pass mark per subject is 40.0.
- A student passes overall only if they score >= 40.0 in every subject.
- Scores < 0 or > 100 are clamped to 0 or 100 respectively; tied top performers are all displayed.

## 4. Algorithm
1. Start and read student count M, subject count N, low-average alert threshold, and N subject names.
2. Loop M times to read each student's name and N subject marks (clamped to 0–100) into `marks_matrix`.
3. Perform row-wise traversal to compute each student's total, average, min, max, and PASS/FAIL status; track `highest_avg`.
4. Perform column-wise traversal to compute each subject's total, average, min, max, and pass count; collect subjects below threshold.
5. Print the row-wise matrix table, subject-wise table, all top performers matching `highest_avg`, and low-average subject alerts, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read M students, N subjects, threshold & matrix/]
    B --> C[Row-wise loop: compute student totals, averages & PASS/FAIL]
    C --> D[Column-wise loop: compute subject averages & pass counts]
    D --> E{Any subject avg < threshold?}
    E -- Yes --> F[Add subject to low-average alert list]
    E -- No --> G[No low-average subject alerts]
    F --> H[/Print matrix tables, top performers & alerts/]
    G --> H
    H --> I([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT M, N, low_avg_threshold, subject_names[N]
  INITIALIZE marks_matrix = []
  FOR i = 0 TO M-1 DO
    READ student_names[i] and row_marks[N] (clamped 0..100)
    APPEND row_marks TO marks_matrix
  END FOR

  FOR i = 0 TO M-1 DO
    COMPUTE row_total, row_avg, row_max, row_min, passed_all
    UPDATE highest_avg
  END FOR

  FOR j = 0 TO N-1 DO
    COMPUTE col_total, col_avg, col_max, col_min, pass_cnt
    IF col_avg < low_avg_threshold THEN ADD to low_perf_subjects
  END FOR

  PRINT matrix report, top performers, and low-average subject alerts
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
| TC01 | 4x3 matrix with tied top performers & low-avg subject | 4 students, 3 subjects, threshold 60% | Ananya & Charan tied at 87.33%; Physics flagged at 56.75% (< 60%) | Verified (Pass) |
| TC02 | All subjects above threshold (no alerts) | 3 students, 3 subjects, threshold 65% | Gauri top performer (89.0%); zero low-average alerts | Verified (Pass) |
| TC03 | Out-of-range mark clamping & failing student | Marks 105 and -5 entered | Clamped to 100.0 and 0.0; both students marked FAIL; Chemistry < 55% | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: 4x3 Matrix with Top Performers & Low-Average Subject

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: All Subjects Above Threshold (No Alerts)

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Out-of-Range Mark Clamping & Failing Student

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Student Marks Matrix Analyzer cleanly demonstrates 2D nested list indexing in both row-major and column-major order, tie-aware top performer detection, and academic alert generation.
