def ChkDivisible():
    
    No = int(input("Enter the number : "))
    
    if No % 3 == 0 and No % 5 == 0:
        print("Dvisible by both 3 and 5")
    else:
        print("Not divisible by both 3 and 5")

def main():
    ChkDivisible()

if __name__ == "__main__":
    main()