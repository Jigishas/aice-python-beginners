# Build a terminal banner containing a repeated string as a border, an f-string containing a variable, and a label-and-value line created with concatenation.
#Uses string repetition with *

#Uses double-quoted f-string syntax.

name = "Alice"
border = "*" * 30

print(border)
print(f"Welcome, {name}!")