# Case Study 27: Advanced Numeric Pattern Generator

> **Syllabus Focus:** Pattern Generation, Nested Loops, Conditionals, String Alignment, Input Validation

---

## 1. Problem Statement
Create an Advanced Numeric Pattern Generator capable of producing both a Hollow Numeric Diamond and a Symmetric Palindromic Number Diamond based on a user-specified half-height dimension N, with strict validation for invalid dimensions and fixed-width column alignment.

## 2. Objectives
- Validate mode selection (1, 2, or 3) and dimension N (integer 2 to 15) using string checks.
- Use nested `for` loops to construct top and bottom halves of symmetric numeric patterns.
- Compute dynamic cell padding width (`len(str(N)) + 1`) so two-digit numbers remain aligned.
- Render crisp hollow boundary patterns and ascending-descending palindromic rows.

## 3. Assumptions
- Valid dimension range is `2 <= N <= 15` to keep terminal output readable.
- Input validation uses `.isdigit()` string inspection without exception handling.
- Each numeric cell uses uniform padding width so single-digit and two-digit rows align symmetrically.

## 4. Algorithm
1. Start and display pattern modes (1: Hollow Diamond, 2: Palindromic Diamond, 3: Both).
2. Read `mode_raw` and `dim_raw`; verify `mode_raw` in `('1','2','3')` and `dim_raw` is digits in `[2, 15]`.
3. If invalid, print a descriptive error and terminate.
4. Compute `cell_width = len(str(N)) + 1` and build `row_sequence` (`1..N` followed by `N-1..1`).
5. For Hollow Diamond, print leading spaces and place `r` only on the first and last column of `(2*r - 1)` positions.
6. For Palindromic Diamond, print leading spaces, ascending `1..r`, and descending `(r-1)..1`, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read pattern mode and dimension N/]
    B --> C{Mode in 1..3 and 2 <= N <= 15?}
    C -- No --> D[/Print validation error/] --> Z([End])
    C -- Yes --> E[Compute cell_width and symmetric row_sequence]
    E --> F[Generate Hollow Diamond using nested loops if selected]
    F --> G[Generate Palindromic Diamond using nested loops if selected]
    G --> H[/Display aligned numeric pattern/]
    H --> Z
```

## 6. Pseudocode

```text
BEGIN
  INPUT mode_raw, dim_raw
  IF mode_raw NOT IN ('1','2','3') OR NOT valid_int(dim_raw, 2, 15) THEN
    PRINT validation error; STOP
  END IF

  SET n = INT(dim_raw), cell_width = LEN(STR(n)) + 1
  BUILD row_sequence = [1..n] + [n-1..1]

  IF mode == 1 OR mode == 3 THEN
    FOR EACH r IN row_sequence DO
      PRINT leading spaces + r at boundary columns 1 and (2*r - 1)
    END FOR
  END IF

  IF mode == 2 OR mode == 3 THEN
    FOR EACH r IN row_sequence DO
      PRINT leading spaces + [1..r] + [r-1..1]
    END FOR
  END IF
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
| TC01 | Both Hollow & Palindromic Diamonds (N = 5) | Mode=3, N=5 | Outputs symmetric 9-row hollow diamond and 9-row palindromic diamond | Verified (Pass) |
| TC02 | Two-digit alignment check (Hollow Diamond N = 11) | Mode=1, N=11 | Uses 3-char cell width so 10 and 11 align cleanly with 1..9 | Verified (Pass) |
| TC03 | Invalid dimension validation (N = 1) | Mode=2, N=1 | Rejects N=1 cleanly with range error message (2 to 15) | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Both Hollow & Palindromic Diamonds (N = 5)

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Two-Digit Alignment Check (Hollow Diamond N = 11)

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Invalid Dimension Validation (N = 1)

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Advanced Numeric Pattern Generator demonstrates mastery of nested loops, dynamic string alignment, symmetric sequence construction, and robust non-exception input validation.
