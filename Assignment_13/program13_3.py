def IsPerfect(Num):
    Sum = 0

    for i in range(1,Num,1):
        if(Num % i == 0):
            Sum = Sum + i
    return Sum
def main():
    No1 = int(input("Enter the number : "))
    
    Result = 0

    Result = IsPerfect(No1)

    if(Result == No1):
        print("Number is perfect")
    else:
        print("Number is not perfect")

if __name__ == "__main__":
    main()