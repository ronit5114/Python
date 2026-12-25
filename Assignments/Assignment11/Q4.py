No = int(input("Enter the number"))

Rev = 0

while No > 0:
    r = No % 10
    Rev = Rev * 10 + r
    No //= 10

print(Rev)