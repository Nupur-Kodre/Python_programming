def ChkGreater(Value1, Value2):
    if(Value1 > Value2):
        print(Value1, "is greater")
    else:
        print(Value2, "is greater")

def main():

    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    ChkGreater(No1, No2)

if __name__ == "__main__":
    main()