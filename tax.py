# Federal Income Tax Calculator (2009 rates)

def compute_tax(status, income):
    # Tax brackets for 2009
    brackets = [
        # Each entry: (rate, [single, married_joint, married_separate, head_of_house])
        (0.10, [8350, 16700, 8350, 11950]),
        (0.15, [33950, 67900, 33950, 45500]),
        (0.25, [82250, 137050, 68525, 117450]),
        (0.28, [171550, 208850, 104425, 190200]),
        (0.33, [372950, 372950, 186475, 372950]),
        (0.35, [float("inf"), float("inf"), float("inf"), float("inf")])
    ]

    tax = 0.0
    prev_limit = 0

    for rate, limits in brackets:
        limit = limits[status]
        if income > limit:
            tax += (limit - prev_limit) * rate
            prev_limit = limit
        else:
            tax += (income - prev_limit) * rate
            break

    return tax


def main():
    print("Enter filing status:")
    print("0 - Single")
    print("1 - Married Filing Jointly or Qualifying Widow(er)")
    print("2 - Married Filing Separately")
    print("3 - Head of Household")

    status = int(input("Status: "))
    income = float(input("Enter taxable income: "))

    tax = compute_tax(status, income)
    print(f"Your tax is: ${tax:.2f}")


if __name__ == "__main__":
    main()
