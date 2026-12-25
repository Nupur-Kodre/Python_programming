def Reverse(Num1):

    Rev = 0

    while(Num1 != 0):
        
        Rev = (Rev * 10) + (Num1 % 10)
        Num1 = Num1 // 10
        
    return Rev
        
def main():
    No1 = int(input("Enter number : "))
    Ans = 0

    Ans = Reverse(No1)

    if(Ans == No1):
    
        print("Number is pallindrome")
    
    else:
        print("Number is not pallindrome")

if __name__ == "__main__":
    main()