# Create a comma-separated string containing at least five African countries and a date in DD/MM/YYYY format. Split both strings and print the individual date components using indexes.

countries = "Nigeria, Kenya, South Africa, Egypt, Ghana"
date = "28/12/2026"

country_list = countries.split(", ")
date_components = date.split("/")   

print("Countries:")
for country in country_list:
    print(country)      
print("\nDate components:")
print("Day:", date_components[0])   
print("Month:", date_components[1])
print("Year:", date_components[2])

