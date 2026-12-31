# Ask for the user’s age and convert it directly with age = int(input(...)). Use the age in a calculation, such as estimating a birth year or calculating the years until a milestone.

age = int(input("Please enter your age: "))
current_year = 2026

birth_year = current_year - age

print(f"You were born in {birth_year}.")