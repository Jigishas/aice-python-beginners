# Create price and quantity variables. Use an f-string containing an embedded calculation such as price * quantity, with a format specifier that displays the result to two decimal places.
price = 19.99
quantity = 3
total = price * quantity
print(f"Total: ${total:.2f}")