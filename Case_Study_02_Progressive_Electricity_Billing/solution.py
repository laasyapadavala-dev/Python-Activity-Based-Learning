# Case Study 02: Progressive Electricity Billing
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("        PROGRESSIVE ELECTRICITY BILLING ANALYZER          ")
print("==========================================================")

household_id = input("Enter Household / Meter ID: ").strip()
num_months = int(input("Enter number of billing months to process: "))

fixed_charge = 120.0
monthly_records = []

for i in range(num_months):
    print("\n--- Month " + str(i + 1) + " ---")
    month_name = input("Month Name (e.g., Jan-2026): ").strip()
    units = float(input("Units Consumed (kWh): "))
    rebate_input = input("Eligible for Solar/Early-Pay 5% Rebate? (Y/N): ").strip().upper()

    if units < 0:
        print("Invalid negative units entered; treating as 0 units.")
        units = 0.0

    # Progressive slab computation:
    # 0 - 100 units   : Rs. 3.50/unit
    # 101 - 250 units : Rs. 5.00/unit
    # 251 - 500 units : Rs. 6.50/unit
    # Above 500 units : Rs. 8.00/unit
    energy_charge = 0.0
    if units <= 100:
        energy_charge = units * 3.50
    elif units <= 250:
        energy_charge = (100 * 3.50) + ((units - 100) * 5.00)
    elif units <= 500:
        energy_charge = (100 * 3.50) + (150 * 5.00) + ((units - 250) * 6.50)
    else:
        energy_charge = (100 * 3.50) + (150 * 5.00) + (250 * 6.50) + ((units - 500) * 8.00)

    # High-consumption surcharge: 10% on energy charge if units > 400
    surcharge = 0.0
    if units > 400:
        surcharge = energy_charge * 0.10

    subtotal = energy_charge + fixed_charge + surcharge

    rebate = 0.0
    if rebate_input == "Y":
        rebate = subtotal * 0.05

    net_bill = subtotal - rebate
    record = (month_name, units, energy_charge, surcharge, rebate, net_bill)
    monthly_records.append(record)

print("\n==========================================================")
print("       BILLING STATEMENT - HOUSEHOLD ID: " + household_id)
print("==========================================================")
print(f"{'Month':<12}{'Units':<9}{'Energy(Rs)':<13}{'Surchg':<10}{'Rebate':<10}{'Net Bill(Rs)'}")
print("-" * 70)

total_units = 0.0
total_bill = 0.0
max_bill = -1.0
max_month = ""
min_bill = -1.0
min_month = ""

for rec in monthly_records:
    m_name, u, e_chg, s_chg, reb, net = rec
    print(f"{m_name:<12}{round(u, 1):<9}{round(e_chg, 2):<13}{round(s_chg, 2):<10}{round(reb, 2):<10}{round(net, 2)}")
    total_units = total_units + u
    total_bill = total_bill + net

    if max_bill < 0 or net > max_bill:
        max_bill = net
        max_month = m_name
    if min_bill < 0 or net < min_bill:
        min_bill = net
        min_month = m_name

print("-" * 70)
if num_months > 0:
    avg_bill = total_bill / num_months
    avg_units = total_units / num_months
    print("Total Units Consumed : " + str(round(total_units, 2)) + " kWh (Avg: " + str(round(avg_units, 2)) + " kWh/month)")
    print("Total Bill Paid      : Rs. " + str(round(total_bill, 2)) + " (Avg: Rs. " + str(round(avg_bill, 2)) + "/month)")
    print("Highest Bill Month   : " + max_month + " (Rs. " + str(round(max_bill, 2)) + ")")
    print("Lowest Bill Month    : " + min_month + " (Rs. " + str(round(min_bill, 2)) + ")")

print("\n--- Month-over-Month Unusual Increase Detection (>30% spike) ---")
unusual_found = False
for idx in range(1, len(monthly_records)):
    prev_m, prev_u, prev_e, prev_s, prev_r, prev_bill = monthly_records[idx - 1]
    curr_m, curr_u, curr_e, curr_s, curr_r, curr_bill = monthly_records[idx]

    if prev_bill > 0:
        pct_change = ((curr_bill - prev_bill) / prev_bill) * 100.0
        if pct_change > 30.0:
            unusual_found = True
            print("ALERT: " + prev_m + " -> " + curr_m + " increased by " + str(round(pct_change, 2)) + "% (Rs. " + str(round(prev_bill, 2)) + " -> Rs. " + str(round(curr_bill, 2)) + ")")

if not unusual_found:
    print("No unusual month-over-month bill spikes (>30%) detected.")
