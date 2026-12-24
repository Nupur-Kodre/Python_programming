def ChkDivisible(Value1):
    if(((Value1 % 3) == 0) and ((Value1 % 5) == 0)):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

def main():

    No1 = int(input("Enter number : "))
   
    ChkDivisible(No1)

if __name__ == "__main__":
    main()