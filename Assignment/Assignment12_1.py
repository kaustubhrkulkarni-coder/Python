#1. Write a program which accepts one character and checks
# whether it is vowel or consonant.
# Input: a Output: Vowel
def vowel(char):
    if(len(char)>1):
        print("enter only one character")
        return
    if(char == "a" or char == "A" or char == "e" or char == "E" or char == "i" or char == "I" or char == "o" or char == "O" or char == "u" or char == "U"):
        return True
    else:
        return False

def main():
    Ret = False
    char = input("Enter charactor to check vowel or consonant :-> ")
    Ret = vowel(char)
    if(Ret == True):
        print("Chractor is vowel")
    else:
        print("character is Consonant")


if __name__ == "__main__":
    main()