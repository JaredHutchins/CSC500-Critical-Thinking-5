# CSU Global Bookstore Book Club Points
# This program calculates book club points based on books purchased.

books_purchased = -1

# Get a valid number of books purchased.
while books_purchased < 0:
    try:
        books_purchased = int(input("Enter the number of books purchased this month: "))
        if books_purchased < 0:
            print("Please enter 0 or a positive whole number.")
    except ValueError:
        print("Please enter a whole number.")

# Award points based on the number of books purchased.
if books_purchased >= 8:
    points = 60
elif books_purchased >= 6:
    points = 30
elif books_purchased >= 4:
    points = 15
elif books_purchased >= 2:
    points = 5
else:
    points = 0

print("\nBook Club Points Summary")
print("------------------------")
print(f"Books purchased: {books_purchased}")
print(f"Points awarded: {points}")
