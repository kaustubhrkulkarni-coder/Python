#5 Write a program which accepts one number and checks whether it is palindrome or not.
#Input: 121
# Output:palindrome

def palindrome(iValue):
    if (iValue < 0):
        return
    original = iValue
    revNum = 0
    while iValue > 0:
        revNum = (revNum * 10) + (iValue % 10)
        iValue = iValue // 10

    return original == revNum

def main():
    num = 0
    Ret = False
    num = int(input("Enter number to check number is palindrome or not :- "))

    Ret = palindrome(num)
    if(Ret == True):
        print("number is palendrome")
    else:
        print("number is not palindrome")
       

if __name__ == "__main__":
    main()