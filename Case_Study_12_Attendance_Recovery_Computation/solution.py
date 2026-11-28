# Case Study 12: Attendance Recovery Computation
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("           ATTENDANCE RECOVERY COMPUTATION TOOL           ")
print("==========================================================")

student_name = input("Enter Student Name: ").strip()
attended = int(input("Enter classes attended so far: "))
total_classes = int(input("Enter total classes conducted so far: "))
threshold_pct = float(input("Enter required eligibility threshold (%): "))

num_scenarios = int(input("Enter number of future attendance scenarios to evaluate: "))
scenarios = []
for i in range(num_scenarios):
    label = input("  Scenario " + str(i + 1) + " name (e.g., Full-100%, Realistic-85%): ").strip()
    rate = float(input("  Expected future attendance % in this scenario (1-100): "))
    scenarios.append((label, rate))

if total_classes <= 0 or attended < 0 or attended > total_classes or threshold_pct <= 0 or threshold_pct > 100:
    print("\nError: Invalid input values. Ensure 0 <= attended <= total_classes > 0 and 0 < threshold <= 100.")
else:
    current_pct = (attended / total_classes) * 100.0
    print("\n==========================================================")
    print("Student            : " + student_name)
    print("Current Record     : " + str(attended) + " / " + str(total_classes) + " classes")
    print("Current Percentage : " + str(round(current_pct, 2)) + "%")
    print("Target Threshold   : " + str(round(threshold_pct, 2)) + "%")
    print("==========================================================")

    if current_pct >= threshold_pct:
        print("\nStatus: ALREADY ELIGIBLE! No recovery classes required.")
        # Also compute maximum consecutive absences affordable while staying eligible
        safe_absences = 0
        while ((attended) / (total_classes + safe_absences + 1)) * 100.0 >= threshold_pct:
            safe_absences = safe_absences + 1
        print("Buffer: You can miss up to " + str(safe_absences) + " upcoming classes and stay >= " + str(threshold_pct) + "%.")
    else:
        shortfall_pct = threshold_pct - current_pct
        print("\nStatus: SHORTFALL of " + str(round(shortfall_pct, 2)) + "% below eligibility.")

        # Consecutive 100% attendance recovery
        k_consecutive = 0
        while ((attended + k_consecutive) / (total_classes + k_consecutive)) * 100.0 < threshold_pct:
            k_consecutive = k_consecutive + 1
        new_pct_consec = ((attended + k_consecutive) / (total_classes + k_consecutive)) * 100.0
        print("\nMinimum Consecutive Classes Needed (100% attendance): " + str(k_consecutive))
        print("  -> Projected Attendance after " + str(k_consecutive) + " classes: " + str(round(new_pct_consec, 2)) + "%")

    print("\n--- Future Attendance Scenario Analysis ---")
    print(f"{'Scenario':<22}{'Rate %':<10}{'Classes Needed':<18}{'Projected % / Remark'}")
    print("-" * 72)

    for sc in scenarios:
        label, rate = sc
        if current_pct >= threshold_pct:
            print(f"{label:<22}{round(rate, 1):<10}{'0':<18}Already eligible")
        elif rate <= threshold_pct:
            print(f"{label:<22}{round(rate, 1):<10}{'Unreachable':<18}Future rate <= target ({threshold_pct}%)")
        else:
            # Simulate class-by-class with fractional attendance rate
            future_total = 0
            future_attended = 0.0
            max_limit = 10000
            found = False
            while future_total < max_limit:
                future_total = future_total + 1
                future_attended = future_total * (rate / 100.0)
                proj_pct = ((attended + future_attended) / (total_classes + future_total)) * 100.0
                if proj_pct >= threshold_pct:
                    found = True
                    print(f"{label:<22}{round(rate, 1):<10}{str(future_total):<18}{round(proj_pct, 2)}% (attend ~{round(future_attended, 1)}/{future_total})")
                    break
            if not found:
                print(f"{label:<22}{round(rate, 1):<10}{'>10000':<18}Exceeds simulation horizon")
