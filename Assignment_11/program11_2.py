def CountDigit(Num1):

    iCount = 0

    while(Num1 % 10 != 0):
        Num1 = Num1 // 10
        iCount = iCount + 1

    return iCount
        
def main():
    No1 = int(input("Enter number : "))
    Ans = 0

    Ans = CountDigit(No1)

    print("digits are : ",Ans)

if __name__ == "__main__":
    main()