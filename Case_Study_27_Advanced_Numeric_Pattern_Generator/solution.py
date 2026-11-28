# Case Study 27: Advanced Numeric Pattern Generator
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, pattern generation, lists, tuples, and unpacking.

print("==========================================================")
print("            ADVANCED NUMERIC PATTERN GENERATOR            ")
print("==========================================================")
print("Pattern Modes:")
print("  1. Hollow Numeric Diamond")
print("  2. Symmetric Palindromic Number Diamond")
print("  3. Generate Both Patterns")

mode_raw = input("Select Pattern Mode (1 / 2 / 3): ").strip()
dim_raw = input("Enter diamond half-height dimension N (2 to 15): ").strip()

# Validate integer input using string checks (no try/except)
valid_dim = False
n = 0
if len(dim_raw) > 0 and dim_raw.isdigit():
    n = int(dim_raw)
    if 2 <= n <= 15:
        valid_dim = True

if mode_raw not in ("1", "2", "3"):
    print("\nError: Invalid pattern mode '" + mode_raw + "'. Choose 1, 2, or 3.")
elif not valid_dim:
    print("\nError: Invalid dimension '" + dim_raw + "'. Dimension N must be an integer between 2 and 15.")
else:
    mode = int(mode_raw)
    cell_width = len(str(n)) + 1

    if mode == 1 or mode == 3:
        print("\n--- Pattern 1: Hollow Numeric Diamond (N = " + str(n) + ") ---")
        row_sequence = []
        for r in range(1, n + 1):
            row_sequence.append(r)
        for r in range(n - 1, 0, -1):
            row_sequence.append(r)

        for r in row_sequence:
            line = ""
            # Leading indentation
            for sp in range(n - r):
                line = line + (" " * cell_width)

            # Row boundary elements
            total_cols = (2 * r) - 1
            for c in range(1, total_cols + 1):
                if c == 1 or c == total_cols:
                    token = str(r)
                    while len(token) < cell_width:
                        token = " " + token
                    line = line + token
                else:
                    line = line + (" " * cell_width)
            print(line)

    if mode == 2 or mode == 3:
        print("\n--- Pattern 2: Symmetric Palindromic Number Diamond (N = " + str(n) + ") ---")
        row_sequence = []
        for r in range(1, n + 1):
            row_sequence.append(r)
        for r in range(n - 1, 0, -1):
            row_sequence.append(r)

        for r in row_sequence:
            line = ""
            for sp in range(n - r):
                line = line + (" " * cell_width)

            # Ascending 1..r
            for val in range(1, r + 1):
                token = str(val)
                while len(token) < cell_width:
                    token = " " + token
                line = line + token

            # Descending (r-1)..1
            for val in range(r - 1, 0, -1):
                token = str(val)
                while len(token) < cell_width:
                    token = " " + token
                line = line + token

            print(line)
