# Rainfall Calculator
# This program calculates total and average rainfall over a period of years.

years = 0

# Get a valid number of years.
while years <= 0:
    try:
        years = int(input("Enter the number of years: "))
        if years <= 0:
            print("Please enter a number greater than 0.")
    except ValueError:
        print("Please enter a whole number.")

total_months = years * 12
total_rainfall = 0.0

# The outer loop runs once for each year.
for year in range(1, years + 1):
    print(f"\nYear {year}")

    # The inner loop runs once for each month.
    for month in range(1, 13):
        rainfall = -1.0

        # Get a valid rainfall amount.
        while rainfall < 0:
            try:
                rainfall = float(input(f"Enter rainfall in inches for month {month}: "))
                if rainfall < 0:
                    print("Please enter 0 or a positive number.")
            except ValueError:
                print("Please enter a number.")

        total_rainfall += rainfall

average_rainfall = total_rainfall / total_months

print("\nRainfall Summary")
print("----------------")
print(f"Total months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall per month: {average_rainfall:.2f} inches")
