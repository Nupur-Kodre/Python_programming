def Sequence(Num1):
    for i in range(1,Num1+1,1):
        print(i)

def main():
    No1 = int(input("Enter number : "))
    
    Sequence(No1)

if __name__ == "__main__":
    main()