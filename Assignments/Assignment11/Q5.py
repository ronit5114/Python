Num = int(input("Enter a number: "))

Original = Num
Reverse = 0

while Num > 0:
    digit = Num % 10
    Reverse = Reverse * 10 + digit
    Num = Num // 10

if Original == Reverse:
    print("Palindrome")
else:
    print("Not a palindrome")