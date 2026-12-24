def Multi(Value1):
    for i in range(1,11,1):
        Multiple = Value1 * i
        print(Multiple)

def main():

    No1 = int(input("Enter number : "))
    Multi(No1)

if __name__ == "__main__":
    main()