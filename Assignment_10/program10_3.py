def Fact(Value1):
    nSum = 1

    for i in range(1,Value1 +1,1):
        nSum = nSum * i
    return nSum

def main():

    No1 = int(input("Enter number : "))
    Result = 0
    
    Result = Fact(No1)

    print("Factorial is : ",Result)

if __name__ == "__main__":
    main()