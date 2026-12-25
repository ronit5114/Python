def Print_Binary_Values(num):
    if(num > 1):
        Print_Binary_Values(num // 2)
    print(num % 2, end="")

def main():

    num = int(input("Enter the number : "))

    for i in range(1, num + 1):
        Print_Binary_Values(i)
        print(end=" ")

if __name__ == "__main__":
    main()