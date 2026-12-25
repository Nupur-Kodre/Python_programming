def Summation(Num1):

    iSum = 0

    while(Num1 % 10 != 0):
        
        iSum = iSum + (Num1 % 10)
        Num1 = Num1 // 10

    return iSum
        
def main():
    No1 = int(input("Enter number : "))
    Ans = 0

    Ans = Summation(No1)

    print("Summation is : ",Ans)

if __name__ == "__main__":
    main()