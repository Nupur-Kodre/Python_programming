def Area(Length, breadth):
    Ans = 0
    Ans = Length * breadth
    return Ans

def main():
    No1 = int(input("Enter the length : "))
    No2 = int(input("Enter the breadth : "))
    Result = 0

    Result = Area(No1,No2)
    print("Area of rectangle is : ",Result)

if __name__ == "__main__":
    main()