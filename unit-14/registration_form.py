# Collect at least four details, such as name, country, age, and GPA. Clean the text fields using method chaining and display a formatted registration summary.

name = input("Please enter your name: ").strip().title()
country = input("Please enter your country: ").strip().title()
age = int(input("Please enter your age: "))
gpa = float(input("Please enter your GPA: "))

# Display formatted registration summary
print("\nRegistration Summary")
print("-" * 30)
print(f"Name: {name}")
print(f"Country: {country}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f}")
print(f"Hello {name}, from {country}, aged {age}, with a GPA of {gpa:.2f}. Welcome to the program!")