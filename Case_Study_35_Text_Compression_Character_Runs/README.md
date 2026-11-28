# Case Study 35: Text Compression Using Character Runs

> **Syllabus Focus:** Strings, Indexing, While Loops, For Loops, Tuples, Compression Analysis

---

## 1. Problem Statement
Implement a Text Compression utility using Run-Length Encoding (RLE) that encodes strings by grouping consecutive repeated characters, verifies lossless reconstruction by decoding, and compares original versus encoded lengths to identify cases where encoding is not beneficial.

## 2. Objectives
- Encode strings into `<char><count>` character runs using character traversal loops.
- Decode the encoded string back to verify lossless round-trip integrity.
- Compare original and encoded lengths, compute bytes saved and compression percentage.
- Explicitly classify results as Beneficial, Neutral, or Not Beneficial (Expanded).

## 3. Assumptions
- Encoding format emits `<char><run_count>` for every run (e.g., `AAAB` -> `A3B1`).
- Encoding is case-sensitive (`a` and `A` are distinct characters).
- Inputs are non-digit text strings for unambiguous RLE decoding; empty strings are handled safely.

## 4. Algorithm
1. Start and read the number of strings N, then collect all N strings into `inputs`.
2. For each string, handle empty string safely; otherwise initialize `current_char = original[0]` and `run_count = 1`.
3. Traverse index `1` to `len - 1`: increment `run_count` if matching, else append `current_char + str(run_count)` to `encoded` and reset.
4. Decode `encoded` using a `while` loop reading each character and multi-digit run count to verify `decoded == original`.
5. Compare `len(encoded)` vs `len(original)` to compute savings, ratio %, and verdict (`Beneficial`, `Neutral`, or `Not Beneficial`).
6. Display the formatted compression analysis table and summary counts, then stop.

## 5. Flowchart

![Flowchart](./flowchart.png)

```mermaid
flowchart TD
    A([Start]) --> B[/Read N input strings/]
    B --> C{Is string empty?}
    C -- Yes --> D[Set encoded = empty and status Empty String]
    C -- No --> E[Group consecutive runs into char+count string]
    E --> F[Decode back via while loop to verify lossless match]
    F --> G{enc_len < orig_len?}
    G -- Yes --> H[Classify Beneficial and compute savings %]
    G -- No --> I[Classify Neutral or Not Beneficial]
    D --> J[/Print RLE comparison table & summary/]
    H --> J
    I --> J
    J --> K([End])
```

## 6. Pseudocode

```text
BEGIN
  INPUT num_strings
  READ strings INTO inputs[]
  FOR EACH original IN inputs DO
    IF LEN(original) == 0 THEN SET encoded = "", decoded = ""
    ELSE
      RUN RLE loop to build encoded string
      RUN decode while-loop to reconstruct decoded string
    END IF
    COMPUTE saved = LEN(original) - LEN(encoded)
    CLASSIFY AS Beneficial / Neutral / Not Beneficial
    APPEND result tuple TO results[]
  END FOR
  PRINT analysis table and summary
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
| TC01 | Beneficial vs non-beneficial string mix | AAAAABBBCCDAA, ABCDE, AABBCC, WWW...BBB | 2 Beneficial (53.8%, 75.0%), 1 Neutral (AABBCC), 1 Expanded (ABCDE -> A1B1C1D1E1) | Verified (Pass) |
| TC02 | Single character & empty string edge cases | Z, '', zzzzzzzzzz | Z expands (1->2), empty handled safely, 10x z compresses 70% | Verified (Pass) |
| TC03 | Case-sensitivity & symbol runs | aaAAbbBB, ---===+++, Python | Preserves case (a2A2b2B2), compresses symbols (33.3%), flags Python as Expanded | Verified (Pass) |

## 9. Output Screenshots

#### Test Case 1: Beneficial vs Non-Beneficial String Mix

![Test Case 1 Output](./screenshots/test_case_1.png)

#### Test Case 2: Single Character & Empty String Edge Cases

![Test Case 2 Output](./screenshots/test_case_2.png)

#### Test Case 3: Mixed Case Sensitivity & Symbols

![Test Case 3 Output](./screenshots/test_case_3.png)


## 10. Conclusion
The RLE Text Compression analyzer effectively demonstrates string indexing, run counting, lossless decoding verification, and clear detection of when RLE expands rather than compresses data.
