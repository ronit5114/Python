Num = int(input("Enter a number: "))

count = 0

while Num > 0:
    Num = Num // 10
    count += 1

print("Length of the number:", count)