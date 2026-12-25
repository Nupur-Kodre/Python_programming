def Calculate(Num1,Num2):
    print("Addition is : ",Num1+Num2)
    print("Subtraction is : ",Num1-Num2)
    print("Multiplication is : ",Num1*Num2)
    print("Division is : ",Num1%Num2)

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Calculate(No1,No2)

if __name__ == "__main__":
    main()