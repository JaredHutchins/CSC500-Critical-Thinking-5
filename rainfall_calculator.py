# Rainfall Calculator
# This program calculates total and average rainfall over a period of years.

valid_years = False

# Get a valid number of years.
while not valid_years:
    years_input = input("Enter the number of years: ")

    if years_input.isdigit() and int(years_input) > 0:
        years = int(years_input)
        valid_years = True
    else:
        print("Please enter a positive whole number.")

total_months = years * 12
total_rainfall = 0.0

# The outer loop runs once for each year.
for year in range(1, years + 1):
    print(f"\nYear {year}")

    # The inner loop runs once for each month.
    for month in range(1, 13):
        valid_rainfall = False

        # Get a valid rainfall amount.
        while not valid_rainfall:
            try:
                rainfall = float(input(f"Enter rainfall in inches for month {month}: "))
                if rainfall < 0:
                    print("Please enter 0 or a positive number.")
                else:
                    valid_rainfall = True
            except ValueError:
                print("Please enter a number.")

        total_rainfall += rainfall

average_rainfall = total_rainfall / total_months

print("\nRainfall Summary")
print("----------------")
print(f"Total months: {total_months}")
print(f"Total rainfall: {total_rainfall:.2f} inches")
print(f"Average rainfall per month: {average_rainfall:.2f} inches")
