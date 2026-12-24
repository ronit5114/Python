List = list()

No = int(input("Enter the number : "))

for i in range(1, No+1, 1):
    if i % 2 == 0:
        List.append(i)

print(List)