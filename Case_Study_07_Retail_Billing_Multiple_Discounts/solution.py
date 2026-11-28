# Case Study 07: Retail Billing with Multiple Discount Rules
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==================================================================")
print("         RETAIL BILLING SYSTEM WITH MULTIPLE DISCOUNT RULES       ")
print("==================================================================")

customer_name = input("Enter Customer Name: ").strip()
is_member = input("Loyalty Member (extra 5% discount)? (Y/N): ").strip().upper()
num_items = int(input("Enter number of distinct products purchased: "))

max_concession_cap = 2500.00
cart_items = []

for i in range(num_items):
    print("\n--- Product " + str(i + 1) + " ---")
    item_name = input("Product Name: ").strip()
    category = input("Category (Grocery / Clothing / Electronics / Books): ").strip().lower()
    qty = int(input("Quantity: "))
    unit_price = float(input("Unit Price (Rs.): "))

    if qty <= 0 or unit_price < 0:
        print("Invalid quantity or price; skipping item.")
        continue

    if category == "grocery":
        tax_rate = 0.05
        cat_label = "Grocery"
    elif category == "clothing":
        tax_rate = 0.12
        cat_label = "Clothing"
    elif category == "electronics":
        tax_rate = 0.18
        cat_label = "Electronics"
    elif category == "books":
        tax_rate = 0.00
        cat_label = "Books"
    else:
        tax_rate = 0.10
        cat_label = "General"

    line_subtotal = qty * unit_price
    cart_items.append((item_name, cat_label, qty, unit_price, line_subtotal, tax_rate))

gross_subtotal = 0.0
for item in cart_items:
    name, cat, q, price, sub, t_rate = item
    gross_subtotal = gross_subtotal + sub

# Threshold discount on gross subtotal
if gross_subtotal >= 10000.0:
    threshold_rate = 0.15
elif gross_subtotal >= 5000.0:
    threshold_rate = 0.10
elif gross_subtotal >= 2000.0:
    threshold_rate = 0.05
else:
    threshold_rate = 0.0

member_rate = 0.0
if is_member == "Y":
    member_rate = 0.05

combined_rate = threshold_rate + member_rate
raw_discount = gross_subtotal * combined_rate

cap_applied = False
if raw_discount > max_concession_cap:
    final_discount = max_concession_cap
    cap_applied = True
else:
    final_discount = raw_discount

# Effective discount ratio applied proportionally to each item before category tax
if gross_subtotal > 0:
    discount_ratio = final_discount / gross_subtotal
else:
    discount_ratio = 0.0

print("\n==================================================================")
print("                        ITEMIZED TAX INVOICE                      ")
print("==================================================================")
print("Customer : " + customer_name + " | Loyalty Member: " + is_member)
print("-" * 78)
print(f"{'Item':<16}{'Category':<12}{'Qty':<5}{'Price':<10}{'SubTotal':<11}{'Disc':<9}{'Tax':<9}{'Net'}")
print("-" * 78)

total_tax = 0.0
grand_total = 0.0

for item in cart_items:
    name, cat, q, price, sub, t_rate = item
    item_disc = sub * discount_ratio
    taxable_amt = sub - item_disc
    item_tax = taxable_amt * t_rate
    item_net = taxable_amt + item_tax

    total_tax = total_tax + item_tax
    grand_total = grand_total + item_net

    print(
        f"{name[:15]:<16}{cat:<12}{q:<5}{round(price, 2):<10}"
        f"{round(sub, 2):<11}{round(item_disc, 2):<9}{round(item_tax, 2):<9}{round(item_net, 2)}"
    )

print("-" * 78)
print("Gross Subtotal           : Rs. " + str(round(gross_subtotal, 2)))
print("Threshold Discount Rate  : " + str(round(threshold_rate * 100, 1)) + "%")
print("Loyalty Member Rate      : " + str(round(member_rate * 100, 1)) + "%")
print("Calculated Discount      : Rs. " + str(round(raw_discount, 2)))
if cap_applied:
    print("Concession Cap Applied   : Rs. " + str(round(final_discount, 2)) + " (Max Limit Rs. " + str(round(max_concession_cap, 2)) + ")")
else:
    print("Total Discount Applied   : Rs. " + str(round(final_discount, 2)))
print("Total Category Taxes     : Rs. " + str(round(total_tax, 2)))
print("NET PAYABLE AMOUNT       : Rs. " + str(round(grand_total, 2)))
print("==================================================================")
