a = 10
b = 10

print(id(a) == id(b))

# Prediction: The output will be True because both variables 'a' and 'b' are assigned the same integer value (10), 
#             and in Python, immutable objects share the same memory address.

# Output:
# True