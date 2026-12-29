# Import math and create a short financial or statistical report. Use at least two built-in functions, one math function, and formatted numerical output containing a thousands separator or fixed decimal places.



# Sample financial data
revenue = 1250000.75
expenses = 850000.25
profit = revenue - expenses

# Calculate profit margin (as a percentage)
profit_margin = (profit / revenue) * 100 if revenue != 0 else 0

# Display formatted report
print("Financial Report")
print("-" * 30)
print(f"Revenue: ${revenue:,.2f}")
print(f"Expenses: ${expenses:,.2f}")
print(f"Profit: ${profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")