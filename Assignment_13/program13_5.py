def DisplayGrade(Num):
    if(Num >= 75):
        print("Distinction")
    elif(Num >= 60):
        print("First class")
    elif(Num >= 50):
        print("Second class")
    else:
        print("Fail")

def main():
    No1 = int(input("Enter the marks : "))
    
    Result = 0

    Result = DisplayGrade(No1)

if __name__ == "__main__":
    main()