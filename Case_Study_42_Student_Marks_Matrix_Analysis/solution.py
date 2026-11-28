# Case Study 42: Student Marks Matrix Analysis
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, nested lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("             STUDENT MARKS MATRIX ANALYZER                ")
print("==========================================================")

num_students = int(input("Enter number of students (rows): "))
num_subjects = int(input("Enter number of subjects (columns): "))
low_avg_threshold = float(input("Enter low-average subject alert threshold (e.g., 60.0): "))

subject_names = []
for j in range(num_subjects):
    sname = input("Enter name of Subject " + str(j + 1) + ": ").strip()
    subject_names.append(sname)

student_names = []
marks_matrix = []

for i in range(num_students):
    print("\n--- Student " + str(i + 1) + " ---")
    st_name = input("Student Name: ").strip()
    student_names.append(st_name)
    row_marks = []
    for j in range(num_subjects):
        score = float(input("  " + subject_names[j] + " mark (0-100): "))
        if score < 0:
            score = 0.0
        elif score > 100:
            score = 100.0
        row_marks.append(score)
    marks_matrix.append(row_marks)

print("\n==================================================================")
print("                   MARKS MATRIX & ROW STATISTICS                  ")
print("==================================================================")

header = f"{'Student':<16}"
for sname in subject_names:
    header = header + f"{sname[:8]:<10}"
header = header + f"{'Total':<9}{'Avg%':<9}{'High':<7}{'Low':<7}{'Result'}"
print(header)
print("-" * (16 + (10 * num_subjects) + 38))

student_averages = []
highest_avg = -1.0

for i in range(num_students):
    row = marks_matrix[i]
    row_total = 0.0
    row_max = row[0]
    row_min = row[0]
    passed_all = True

    line = f"{student_names[i][:15]:<16}"
    for j in range(num_subjects):
        val = row[j]
        line = line + f"{round(val, 1):<10}"
        row_total = row_total + val
        if val > row_max:
            row_max = val
        if val < row_min:
            row_min = val
        if val < 40.0:
            passed_all = False

    row_avg = row_total / num_subjects
    student_averages.append((student_names[i], row_total, row_avg, passed_all))
    if row_avg > highest_avg:
        highest_avg = row_avg

    status = "PASS" if passed_all else "FAIL"
    line = line + f"{round(row_total, 1):<9}{round(row_avg, 2):<9}{round(row_max, 1):<7}{round(row_min, 1):<7}{status}"
    print(line)

print("\n==================================================================")
print("                 SUBJECT-WISE COLUMN STATISTICS                   ")
print("==================================================================")
print(f"{'Subject':<16}{'Total':<10}{'Average':<10}{'Highest':<10}{'Lowest':<10}{'Pass Count'}")
print("-" * 68)

low_perf_subjects = []

for j in range(num_subjects):
    col_total = 0.0
    col_max = marks_matrix[0][j]
    col_min = marks_matrix[0][j]
    pass_cnt = 0

    for i in range(num_students):
        val = marks_matrix[i][j]
        col_total = col_total + val
        if val > col_max:
            col_max = val
        if val < col_min:
            col_min = val
        if val >= 40.0:
            pass_cnt = pass_cnt + 1

    col_avg = col_total / num_students
    if col_avg < low_avg_threshold:
        low_perf_subjects.append((subject_names[j], col_avg))

    print(f"{subject_names[j][:15]:<16}{round(col_total, 1):<10}{round(col_avg, 2):<10}{round(col_max, 1):<10}{round(col_min, 1):<10}{pass_cnt}/{num_students}")

print("\n--- Top Performer(s) ---")
for st_name, tot, avg, passed in student_averages:
    if avg == highest_avg:
        print("* " + st_name + " | Total: " + str(round(tot, 2)) + " | Average: " + str(round(avg, 2)) + "%")

print("\n--- Subjects Below Threshold (" + str(low_avg_threshold) + "%) ---")
if len(low_perf_subjects) == 0:
    print("None. All subjects meet or exceed the average threshold.")
else:
    for sub_name, sub_avg in low_perf_subjects:
        print("! " + sub_name + " (Class Average: " + str(round(sub_avg, 2)) + "%)")
