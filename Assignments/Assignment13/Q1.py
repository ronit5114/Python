def Area(Length, Width):
    Result = None
    Result = Length * Width
    return Result

def main():
    len = int(input("Enter the length : "))

    wid = int(input("Enter the width : "))

    Ans = Area(len, wid)

    print("The area of rectangle is : ",Ans)

if __name__ == "__main__":
    main()