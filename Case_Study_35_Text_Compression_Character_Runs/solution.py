# Case Study 35: Text Compression Using Character Runs (Run-Length Encoding)
# Strictly uses: variables, data types, operators, conditionals, loops,
# strings, lists, tuples, tuple operations, and unpacking.

print("==========================================================")
print("        TEXT COMPRESSION USING CHARACTER RUNS (RLE)       ")
print("==========================================================")

num_strings = int(input("Enter number of strings to process: "))
inputs = []

for i in range(num_strings):
    s = input("Enter string " + str(i + 1) + ": ")
    inputs.append(s)

results = []

for original in inputs:
    orig_len = len(original)

    if orig_len == 0:
        encoded = ""
        decoded = ""
    else:
        encoded = ""
        current_char = original[0]
        run_count = 1

        for idx in range(1, orig_len):
            if original[idx] == current_char:
                run_count = run_count + 1
            else:
                encoded = encoded + current_char + str(run_count)
                current_char = original[idx]
                run_count = 1
        encoded = encoded + current_char + str(run_count)

        # Decode back to verify lossless round-trip
        decoded = ""
        pos = 0
        while pos < len(encoded):
            ch = encoded[pos]
            pos = pos + 1
            num_str = ""
            while pos < len(encoded) and "0" <= encoded[pos] <= "9":
                num_str = num_str + encoded[pos]
                pos = pos + 1
            if len(num_str) > 0:
                decoded = decoded + (ch * int(num_str))

    enc_len = len(encoded)
    saved = orig_len - enc_len

    if orig_len == 0:
        verdict = "Empty String"
        ratio_pct = 0.0
    elif enc_len < orig_len:
        verdict = "Beneficial (Compressed)"
        ratio_pct = (saved / orig_len) * 100.0
    elif enc_len == orig_len:
        verdict = "Neutral (Same Length)"
        ratio_pct = 0.0
    else:
        verdict = "Not Beneficial (Expanded)"
        ratio_pct = (saved / orig_len) * 100.0

    roundtrip_ok = (decoded == original)
    results.append((original, encoded, orig_len, enc_len, saved, ratio_pct, verdict, roundtrip_ok))

print("\n==================================================================================")
print("                         RUN-LENGTH ENCODING ANALYSIS REPORT                      ")
print("==================================================================================")
print(f"{'Original':<18}{'Encoded':<20}{'Orig':<6}{'Enc':<6}{'Saved':<7}{'Ratio%':<9}{'Status'}")
print("-" * 82)

beneficial_count = 0
not_beneficial_count = 0

for row in results:
    orig, enc, o_len, e_len, saved, ratio, verdict, ok = row
    if e_len < o_len:
        beneficial_count = beneficial_count + 1
    elif e_len > o_len:
        not_beneficial_count = not_beneficial_count + 1

    o_disp = orig if len(orig) <= 16 else orig[:13] + "..."
    e_disp = enc if len(enc) <= 18 else enc[:15] + "..."
    print(f"{o_disp:<18}{e_disp:<20}{o_len:<6}{e_len:<6}{saved:<7}{round(ratio, 1):<9}{verdict}")
    if not ok:
        print("  [Warning] Lossless decode mismatch (input contained digits).")

print("-" * 82)
print("Summary: Total=" + str(len(results)) + " | Beneficial=" + str(beneficial_count) + " | Not Beneficial (Expanded)=" + str(not_beneficial_count))
