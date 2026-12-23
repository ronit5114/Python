def ChkGreater():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    if No1 > No2:
        print(f"{No1} is greater")
    else:
        print(f"{No2} is greater")

def main():
    ChkGreater()

if __name__ == "__main__":
    main()