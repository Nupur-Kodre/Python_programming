def Sequence(Num1):
    for i in range(Num1,0,-1):
        print(i)

def main():
    No1 = int(input("Enter number : "))
    
    Sequence(No1)

if __name__ == "__main__":
    main()