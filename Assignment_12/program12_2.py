def Factorial(Num1):

    for i in range(1,Num1+1,1):
        if(Num1 % i == 0):
            
            print(i);

def main():
    No1 = int(input("Enter number : "))
    
    Factorial(No1)

if __name__ == "__main__":
    main()