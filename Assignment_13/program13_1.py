def Area(radius):
    Ans = 0
    Ans = 3.14 * radius*radius
    return Ans

def main():
    No1 = int(input("Enter the radius :"))
    
    Result = 0

    Result = Area(No1)
    print("Area of circle is : ",Result)

if __name__ == "__main__":
    main()