def Cube(Value1):
    return(Value1 * Value1 * Value1)

def main():

    No1 = int(input("Enter number : "))
   
    Result = 0;

    Result = Cube(No1)

    print("Cube is : ",Result)

if __name__ == "__main__":
    main()