# Simulate distributing items evenly among groups. Use // to calculate complete shares and % to calculate leftovers. Also determine whether a number is even or odd using % 2 == 0.

# Number of items and groups
items = 25
groups = 4

# Calculate complete shares
shares = items // groups

# Calculate leftover items
leftovers = items % groups

print("Items per group:", shares)
print("Leftover items:", leftovers)

# Check whether a number is even or odd
number = 10

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")