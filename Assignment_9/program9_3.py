def Square(Value1):
    return(Value1 * Value1)

def main():

    No1 = int(input("Enter number : "))
   
    Result = 0;

    Result = Square(No1)

    print("Square is : ",Result)

if __name__ == "__main__":
    main()