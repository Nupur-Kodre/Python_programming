def Prime(Num1):

    Result = True

    for i in range(2,(int(Num1/2)+1),1):
        if(Num1 % i == 0):
            Result = False

    return Result
        
def main():
    No1 = int(input("Enter number : "))
    Ans = 0

    Ans = Prime(No1)

    if(Ans == True):
        print("Number is prime")
    else:
        print("Number is not prime")

if __name__ == "__main__":
    main()