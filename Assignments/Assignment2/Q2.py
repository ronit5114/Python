a = 10
b = 10

print(id(a))
print(id(b))

a1 = [10]
b1 = [10]

print(id(a1))
print(id(b1))

# OUTPUT:
#  a = 140730277749960
#  b = 140730277749960

#  a1 = 1807856787776
#  b1 = 1807856935808

# Reasoning:
# For immutable objects (like integers), Python optimizes memory usage by reusing the same object for equal values.
# For mutable objects (like lists), each object has a unique identity, even if they contain the same elements.