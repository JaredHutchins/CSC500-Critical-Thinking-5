# Rainfall Calculator
# This program calculates total and average rainfall over a period of years.

years = int(input("Enter the number of years: "))

total_months = years * 12
total_rainfall = 0.0

# The outer loop runs once for each year.
for year in range(1, years + 1):
    print(f"\nYear {year}")

    # The inner loop runs once for each month.
    for month in range(1, 13):
        rainfall = float(input(f"Enter rainfall in inches for month {month}: "))
        total_rainfall += rainfall

average_rainfall = total_rainfall / total_months

print("\nRainfall Summary")
print("----------------")
print(f"Total months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall per month: {average_rainfall:.2f} inches")
