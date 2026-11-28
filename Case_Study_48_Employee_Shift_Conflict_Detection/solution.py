# Case Study 48: Tuple-Based Employee Shift Conflict Detection
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("      TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTOR        ")
print("==========================================================")

num_shifts = int(input("Enter total number of shift assignments: "))

shifts = []
invalid_shifts = []

for i in range(num_shifts):
    print("\n--- Shift Assignment " + str(i + 1) + " ---")
    emp_id = input("Employee ID: ").strip()
    emp_name = input("Employee Name: ").strip()
    day = input("Day (e.g., Mon, Tue): ").strip()
    start_str = input("Start Time (HH:MM in 24-hr format): ").strip()
    end_str = input("End Time (HH:MM in 24-hr format): ").strip()
    dept = input("Department: ").strip()

    # Validate HH:MM format and convert to minutes since midnight
    valid_time = True
    start_min = -1
    end_min = -1

    if len(start_str) == 5 and start_str[2] == ":" and start_str[:2].isdigit() and start_str[3:].isdigit():
        sh = int(start_str[:2])
        sm = int(start_str[3:])
        if 0 <= sh <= 23 and 0 <= sm <= 59:
            start_min = (sh * 60) + sm
        else:
            valid_time = False
    else:
        valid_time = False

    if len(end_str) == 5 and end_str[2] == ":" and end_str[:2].isdigit() and end_str[3:].isdigit():
        eh = int(end_str[:2])
        em = int(end_str[3:])
        if (0 <= eh <= 23 and 0 <= em <= 59) or (eh == 24 and em == 0):
            end_min = (eh * 60) + em
        else:
            valid_time = False
    else:
        valid_time = False

    if not valid_time or end_min <= start_min:
        invalid_shifts.append((emp_id, emp_name, day, start_str, end_str, dept))
    else:
        # Store core tuple and extend using tuple concatenation (+)
        base_tuple = (emp_id, emp_name, day)
        time_tuple = (start_str, end_str, start_min, end_min, dept)
        shift_tuple = base_tuple + time_tuple
        shifts.append(shift_tuple)

conflicts = []
conflicted_emp_ids = []
all_emp_records = []

for s in shifts:
    eid, ename, d, s_str, e_str, s_m, e_m, dpt = s
    already_listed = False
    for rec in all_emp_records:
        if rec[0] == eid:
            already_listed = True
            break
    if not already_listed:
        all_emp_records.append((eid, ename))

# Pairwise tuple comparison for overlapping intervals on same employee & day
total_valid = len(shifts)
for i in range(total_valid):
    eid1, ename1, day1, s1_str, e1_str, s1, e1, dept1 = shifts[i]
    for j in range(i + 1, total_valid):
        eid2, ename2, day2, s2_str, e2_str, s2, e2, dept2 = shifts[j]

        if eid1 == eid2 and day1.lower() == day2.lower():
            # Overlap condition: start1 < end2 and start2 < end1
            if s1 < e2 and s2 < e1:
                overlap_start = s1 if s1 > s2 else s2
                overlap_end = e1 if e1 < e2 else e2
                overlap_mins = overlap_end - overlap_start

                conflicts.append((
                    eid1, ename1, day1,
                    s1_str + "-" + e1_str + " (" + dept1 + ")",
                    s2_str + "-" + e2_str + " (" + dept2 + ")",
                    overlap_mins
                ))
                if eid1 not in conflicted_emp_ids:
                    conflicted_emp_ids.append(eid1)

print("\n==========================================================================")
print("                        SHIFT SCHEDULE VALIDATION REPORT                  ")
print("==========================================================================")
print("Valid Shift Tuples Processed : " + str(len(shifts)))
print("Invalid Shift Entries        : " + str(len(invalid_shifts)))

if len(invalid_shifts) > 0:
    print("\n--- Invalid Shift Entries ---")
    for inv in invalid_shifts:
        eid, ename, day, st, en, dept = inv
        print("  ! " + eid + " (" + ename + ") | " + day + " " + st + "-" + en + " [" + dept + "] -> Invalid time range/format")

print("\n--- Detected Overlapping Shift Conflicts ---")
if len(conflicts) == 0:
    print("No overlapping shift conflicts detected.")
else:
    print(f"{'Emp ID':<10}{'Name':<16}{'Day':<7}{'Shift A':<22}{'Shift B':<22}{'Overlap'}")
    print("-" * 86)
    for c in conflicts:
        eid, ename, day, sh_a, sh_b, ov_mins = c
        print(f"{eid:<10}{ename:<16}{day:<7}{sh_a:<22}{sh_b:<22}{ov_mins} min")

print("\n--- Employee Conflict Summary ---")
print("Employees WITH Conflicts:")
if len(conflicted_emp_ids) == 0:
    print("  None")
else:
    for eid, ename in all_emp_records:
        if eid in conflicted_emp_ids:
            print("  * " + eid + " - " + ename)

print("Conflict-Free Employees:")
clean_count = 0
for eid, ename in all_emp_records:
    if eid not in conflicted_emp_ids:
        clean_count = clean_count + 1
        print("  * " + eid + " - " + ename)
if clean_count == 0:
    print("  None")
