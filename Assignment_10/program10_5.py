def Sum(Value1):
   
    for i in range(1,Value1 +1,2):
        print(i)
    
def main():

    No1 = int(input("Enter number : "))
   
    Sum(No1)

if __name__ == "__main__":
    main()