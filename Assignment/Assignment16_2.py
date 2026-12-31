#2. Write a program which contains one function named as ChkNum() 
# which accept one parameter as number. If number is even then 
# it should display “Even number” otherwise display “Odd number” on console. 
# Input : 11    Output : Odd Number
# Input : 8    Output : Even Number

def CheckNum(Num):
    if(Num % 2 == 0):
        return True
    else:
        return False

def main():
    No1 = int(input("Enter number to check Even or odd :- "))
    Ret = False
    Ret = CheckNum(No1)
    if (Ret == True):
        print("Even Nummber")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()