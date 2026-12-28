# Create at least two strings containing extra whitespace and inconsistent capitalisation. Clean them using .strip() with .title() or .lower(). Use .replace() at least once and print the original and cleaned values.

First_name = "  jOseph  "
Last_name = "  Gachuru  "

print("Original first name:", First_name)
print("Original last name:", Last_name)

Cleaned_first_name = First_name.strip().title()
Cleaned_last_name = Last_name.strip().title()   

print("Cleaned first name:", Cleaned_first_name)
print("Cleaned last name:", Cleaned_last_name)

