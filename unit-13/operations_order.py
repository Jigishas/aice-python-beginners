# Demonstrate how parentheses change the result of an expression. Then create a score tracker using at least three augmented assignment operators, such as +=, -=, and *=.
a=4
x = 5
y = 10

z = a + x * y
print("Without parentheses:", z)

b=(a + x) * y
print("With parentheses:", b)

c +=a
d -=x
e *=y

print(c)
print(d)
print(e)