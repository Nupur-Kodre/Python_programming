def IsVowel(ch):
    if((ch == 'a') or (ch == 'e') or (ch == 'i') or (ch == 'o') or (ch == 'u') or
       (ch == 'A') or (ch == 'E') or (ch == 'I') or (ch == 'O') or (ch == 'U')):
        return True
    else:
        return False
    
def main():
    char = str(input("Enter character : "))
    Ans = 0

    Ans = IsVowel(char)

    if(Ans == True):
        print("Character is vowel")
    else:
        print("Character is cosonant")

if __name__ == "__main__":
    main()