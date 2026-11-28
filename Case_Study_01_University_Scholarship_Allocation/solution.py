# Case Study 01: University Scholarship Allocation
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, nested lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("         UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM         ")
print("==========================================================")

num_subjects = int(input("Enter number of subjects: "))
subject_names = []
for s in range(num_subjects):
    sname = input("Enter name of Subject " + str(s + 1) + ": ").strip()
    subject_names.append(sname)

min_subject_mark = float(input("Enter minimum required mark per subject (out of 100): "))
min_aggregate_pct = float(input("Enter minimum required aggregate percentage: "))
min_attendance_pct = float(input("Enter minimum required attendance percentage: "))
max_family_income = float(input("Enter maximum eligible annual family income (INR): "))

num_applicants = int(input("Enter number of applicants: "))

applicants = []
for i in range(num_applicants):
    print("\n--- Applicant " + str(i + 1) + " ---")
    reg_no = input("Registration ID: ").strip()
    name = input("Student Name: ").strip()
    marks = []
    for s in range(num_subjects):
        m = float(input("  Mark in " + subject_names[s] + " (0-100): "))
        marks.append(m)
    attendance = float(input("  Attendance (%): "))
    income = float(input("  Annual Family Income (INR): "))
    applicant_tuple = (reg_no, name, marks, attendance, income)
    applicants.append(applicant_tuple)

eligible_list = []
ineligible_list = []

for record in applicants:
    reg_no, name, marks, attendance, income = record

    total_marks = 0.0
    failed_subjects = []
    valid_marks = True
    for idx in range(num_subjects):
        score = marks[idx]
        if score < 0 or score > 100:
            valid_marks = False
        total_marks = total_marks + score
        if score < min_subject_mark:
            failed_subjects.append(subject_names[idx] + " (" + str(score) + ")")

    aggregate_pct = total_marks / num_subjects
    reasons = []

    if not valid_marks:
        reasons.append("Invalid mark outside 0-100 range")
    if len(failed_subjects) > 0:
        reasons.append("Below subject min in: " + ", ".join(failed_subjects))
    if aggregate_pct < min_aggregate_pct:
        reasons.append("Aggregate " + str(round(aggregate_pct, 2)) + "% < " + str(min_aggregate_pct) + "%")
    if attendance < min_attendance_pct:
        reasons.append("Attendance " + str(round(attendance, 2)) + "% < " + str(min_attendance_pct) + "%")
    if income > max_family_income:
        reasons.append("Income " + str(round(income, 2)) + " > " + str(max_family_income))

    if len(reasons) == 0:
        if aggregate_pct >= 90.0:
            tier = "Merit-Full (100%)"
        elif aggregate_pct >= 80.0:
            tier = "Merit-Half (50%)"
        else:
            tier = "Merit-Quarter (25%)"
        eligible_list.append((reg_no, name, aggregate_pct, attendance, income, tier))
    else:
        ineligible_list.append((reg_no, name, aggregate_pct, reasons))

# Sort eligible applicants using predefined tie-breaking rules:
# 1. Higher aggregate percentage
# 2. Higher attendance percentage
# 3. Lower family income
# 4. Alphabetical order of student name
n = len(eligible_list)
for i in range(n):
    for j in range(0, n - i - 1):
        r1, name1, agg1, att1, inc1, t1 = eligible_list[j]
        r2, name2, agg2, att2, inc2, t2 = eligible_list[j + 1]

        swap = False
        if agg1 < agg2:
            swap = True
        elif agg1 == agg2:
            if att1 < att2:
                swap = True
            elif att1 == att2:
                if inc1 > inc2:
                    swap = True
                elif inc1 == inc2 and name1.lower() > name2.lower():
                    swap = True

        if swap:
            eligible_list[j], eligible_list[j + 1] = eligible_list[j + 1], eligible_list[j]

print("\n==========================================================")
print("           RANKED ELIGIBLE SCHOLARSHIP LIST               ")
print("==========================================================")
if len(eligible_list) == 0:
    print("No applicants met all eligibility criteria.")
else:
    print(f"{'Rank':<6}{'Reg ID':<12}{'Name':<18}{'Agg %':<9}{'Att %':<9}{'Income':<12}{'Tier'}")
    print("-" * 82)
    rank = 1
    for entry in eligible_list:
        reg_no, name, agg, att, inc, tier = entry
        print(f"{rank:<6}{reg_no:<12}{name:<18}{round(agg, 2):<9}{round(att, 2):<9}{round(inc, 2):<12}{tier}")
        rank = rank + 1

print("\n==========================================================")
print("                  INELIGIBLE APPLICANTS                   ")
print("==========================================================")
if len(ineligible_list) == 0:
    print("All applicants were eligible.")
else:
    for entry in ineligible_list:
        reg_no, name, agg, reasons = entry
        print("- " + reg_no + " | " + name + " (Agg: " + str(round(agg, 2)) + "%)")
        for r in reasons:
            print("    * " + r)

print("\nSummary: Total=" + str(len(applicants)) + ", Eligible=" + str(len(eligible_list)) + ", Ineligible=" + str(len(ineligible_list)))
