# Simulate messy registration data containing at least three fields, such as a name, email address, and telephone number. Clean each field through method chaining and print the resulting profile. Include at least one validation using len() or in.

name = "  jOseph  "
email = "test@EXXX.com"
phone = "  0712345678  "

new_name = name.strip().title()
new_email = email.strip().lower()
new_phone = phone.strip()

print("Cleaned Profile:")
print("Name:", new_name)    
print("Email:", new_email)
if len(new_phone) == 10 and new_phone.isdigit():
    print("Phone:", new_phone)  
else:
    print("Invalid phone number:", new_phone)   

    