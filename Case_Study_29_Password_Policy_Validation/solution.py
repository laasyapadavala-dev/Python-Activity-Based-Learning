# Case Study 29: Password Policy Validation Engine
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("            PASSWORD POLICY VALIDATION ENGINE             ")
print("==========================================================")

min_length = 8
special_chars = "!@#$%^&*()-_+="
prohibited_substrings = ["password", "admin", "1234", "qwerty", "welcome", "letmein"]

num_passwords = int(input("Enter number of passwords to validate: "))
password_entries = []

for i in range(num_passwords):
    uname = input("  Entry " + str(i + 1) + " - Username (optional, press Enter to skip): ").strip()
    pwd = input("  Entry " + str(i + 1) + " - Password to check: ")
    password_entries.append((uname, pwd))

valid_count = 0
invalid_count = 0

print("\n==========================================================")
print("                 POLICY VALIDATION REPORT                 ")
print("==========================================================")

for idx in range(len(password_entries)):
    uname, pwd = password_entries[idx]
    failures = []

    # 1. Minimum length & whitespace check
    if len(pwd) < min_length:
        failures.append("Minimum length failed (" + str(len(pwd)) + " < " + str(min_length) + " characters)")

    has_space = False
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in pwd:
        if ch == " " or ch == "\t":
            has_space = True
        elif "A" <= ch <= "Z":
            has_upper = True
        elif "a" <= ch <= "z":
            has_lower = True
        elif "0" <= ch <= "9":
            has_digit = True
        elif ch in special_chars:
            has_special = True

    if has_space:
        failures.append("Contains whitespace character(s)")
    if not has_upper:
        failures.append("Missing at least one uppercase letter (A-Z)")
    if not has_lower:
        failures.append("Missing at least one lowercase letter (a-z)")
    if not has_digit:
        failures.append("Missing at least one numeric digit (0-9)")
    if not has_special:
        failures.append("Missing at least one special character (" + special_chars + ")")

    # 2. Repetition rule: no 3 or more identical consecutive characters
    repeated_char = ""
    for pos in range(len(pwd) - 2):
        if pwd[pos] == pwd[pos + 1] and pwd[pos + 1] == pwd[pos + 2]:
            repeated_char = pwd[pos]
            break
    if repeated_char != "":
        failures.append("Contains 3+ consecutive repeated characters ('" + (repeated_char * 3) + "')")

    # 3. Prohibited substring rule (case-insensitive)
    lower_pwd = pwd.lower()
    matched_banned = []
    for bad in prohibited_substrings:
        if bad in lower_pwd:
            matched_banned.append(bad)
    if len(matched_banned) > 0:
        failures.append("Contains prohibited substring(s): " + ", ".join(matched_banned))

    # 4. Username inclusion check
    if len(uname) >= 3 and uname.lower() in lower_pwd:
        failures.append("Contains the username '" + uname + "'")

    print("\nPassword #" + str(idx + 1) + ": '" + pwd + "' (User: " + (uname if uname != "" else "N/A") + ")")
    if len(failures) == 0:
        valid_count = valid_count + 1
        print("  Result : VALID (Compliant with all policy rules)")
    else:
        invalid_count = invalid_count + 1
        print("  Result : INVALID (" + str(len(failures)) + " rule(s) failed)")
        for f_msg in failures:
            print("    - " + f_msg)

print("\n----------------------------------------------------------")
print("Total Checked: " + str(len(password_entries)) + " | Valid: " + str(valid_count) + " | Invalid: " + str(invalid_count))
