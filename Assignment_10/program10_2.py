def Sum(Value1):
    nSum = 0

    for i in range(1,Value1 +1,1):
        nSum = nSum + i
    return nSum

def main():

    No1 = int(input("Enter number : "))
    Result = 0
    
    Result = Sum(No1)

    print("Sum is : ",Result)

if __name__ == "__main__":
    main()