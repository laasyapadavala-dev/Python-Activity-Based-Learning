# Case Study 29: Password Policy Validation Engine

> **Syllabus Focus:** Strings, Character Traversal, Conditionals, Loops, Lists, Tuples, Unpacking

---

## 1. Problem Statement
Design a Password Policy Validation Engine that inspects candidate passwords against minimum length, whitespace, uppercase/lowercase/digit/special character requirements, consecutive character repetition limits, prohibited weak substrings, and optional username inclusion, reporting every failed condition.

## 2. Objectives
- Traverse password strings character-by-character without regular expressions.
- Detect missing character classes (uppercase, lowercase, digit, special symbol) and disallowed whitespace.
- Use sliding-window index loops to detect 3 or more consecutive identical characters.
- Check case-insensitively for banned weak substrings and username inclusion, explaining every failure.

## 3. Assumptions
- Minimum length is 8 characters; no spaces or tabs are permitted.
- Allowed special characters: `!@#$%^&*()-_+=`.
- Prohibited substrings list: `password`, `admin`, `1234`, `qwerty`, `welcome`, `letmein`.
- Username inclusion check applies when username length is >= 3.

## 4. Algorithm
1. Start and read number of password entries N.
2. Loop N times to collect `(username, password)` tuples.
3. For each entry, initialize an empty `failures` list and check length >= 8.
4. Iterate character-by-character to set boolean flags for whitespace, uppercase, lowercase, digit, and special character.
5. Scan consecutive triples `(pos, pos+1, pos+2)` to catch 3+ identical consecutive characters.
6. Check lowercase password against `prohibited_substrings` and `username`; print VALID or list every failure, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read N username-password tuples/]
    B --> C[Check length >= 8 and scan character classes]
    C --> D[Check 3+ consecutive chars, banned substrings & username]
    D --> E{Any failures recorded?}
    E -- No --> F[Mark VALID and increment valid_count]
    E -- Yes --> G[Mark INVALID and print all failed rules]
    F --> H[/Display summary counts/]
    G --> H
    H --> I([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT num_passwords
  READ (uname, pwd) tuples INTO password_entries[]
  FOR EACH (uname, pwd) IN password_entries DO
    SET failures = []
    IF LEN(pwd) < 8 THEN APPEND length failure
    SCAN characters IN pwd FOR space, upper, lower, digit, special
    APPEND failure FOR EACH missing category or whitespace
    SCAN pos = 0 TO LEN(pwd)-3 FOR pwd[pos] == pwd[pos+1] == pwd[pos+2]
    CHECK lower(pwd) FOR prohibited_substrings and uname
    IF failures is empty THEN PRINT VALID ELSE PRINT INVALID + failures[]
  END FOR
  PRINT summary counts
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
| TC01 | Mixed strong and policy-violating passwords | 4 entries: Str0ng!Pass, Aarav@123, weak, Admin111! | 1 VALID; 3 INVALID (username match, short/missing classes, admin+111) | Verified (Pass) |
| TC02 | Whitespace, prohibited substring, and repetition checks | 3 entries: Qwerty@99, Pass word#1, Xyzzz@2026 | All 3 flagged with exact rule explanations (qwerty, whitespace, zzz) | Verified (Pass) |
| TC03 | All compliant passwords | 2 entries: K9#mP2x!Lq, V7$tR4n@Wz | Both reported VALID (2/2) | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Mixed Strong and Policy-Violating Passwords

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Whitespace, Prohibited Substring, and Repetition Checks

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: All Compliant Passwords

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The Password Policy Validation Engine performs thorough character-level inspection and rule diagnostics using strictly basic string operations, loops, conditionals, and lists.
