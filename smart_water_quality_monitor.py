def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Enter a positive value.")
        except ValueError:
            print("Please enter a valid number.")


def check_water_quality(ph, tds, turbidity):

    print("\n--- WATER QUALITY REPORT ---")

    if 6.5 <= ph <= 8.5:
        print("pH:", ph, "- Within demo range")
    else:
        print("pH:", ph, "- Outside demo range")

    if tds <= 500:
        print("TDS:", tds, "mg/L - Within demo limit")
    else:
        print("TDS:", tds, "mg/L - Above demo limit")

    if turbidity <= 5:
        print("Turbidity:", turbidity, "NTU - Within demo limit")
    else:
        print("Turbidity:", turbidity, "NTU - Above demo limit")

    if 6.5 <= ph <= 8.5 and tds <= 500 and turbidity <= 5:
        print("\nResult: All readings are within demo ranges.")
    else:
        print("\nAlert: Some readings are outside demo ranges.")
        print("Further water testing is recommended.")

    print("\nNote: This program cannot certify drinking-water safety.")


print("SMART WATER QUALITY MONITORING SYSTEM")

ph = get_number("Enter pH value: ")
tds = get_number("Enter TDS (mg/L): ")
turbidity = get_number("Enter turbidity (NTU): ")

check_water_quality(ph, tds, turbidity)
