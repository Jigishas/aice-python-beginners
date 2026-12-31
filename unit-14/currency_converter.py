# Collect an amount using float(input(...)), convert it into at least two other currencies using exchange-rate variables, and display the results with thousands separators and two decimal places.

usd_amount = float(input("Please enter the amount in USD: "))
# Exchange rates (example rates)
eur_rate = 0.85  # Example exchange rate for EUR
gbp_rate = 0.75  # Example exchange rate for GBP

# Convert USD to other currencies
eur_amount = usd_amount * eur_rate
gbp_amount = usd_amount * gbp_rate

# Display the results with formatted output
print(f"Amount in USD: ${usd_amount:,.2f}") 
print(f"Amount in EUR: €{eur_amount:,.2f}")
print(f"Amount in GBP: £{gbp_amount:,.2f}") 