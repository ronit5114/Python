def Area(Radius, PI = 3.14):
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    rad = int(input("Enter the radius : "))

    Ans = Area(rad)

    print("The area of circle is : ",Ans)

if __name__ == "__main__":
    main()