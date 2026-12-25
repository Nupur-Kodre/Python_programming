def Binary(Num):
    Ans = 0
    i = 1

    while(Num != 0):
        Value = Num % 2
        Ans = Ans + (Value * i)
        Num = Num //2
        i = i*10

    return Ans

def main():
    No1 = int(input("Enter the number : "))
    
    Result = 0

    Result = Binary(No1)
    print("Binary Equivalent is :",Result)

if __name__ == "__main__":
    main()