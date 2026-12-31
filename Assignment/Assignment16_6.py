# 6.Write a program which accept number from user and check whether
# that number is positive or negative or zero.
# Input : 11    Output : Positive Number
# Input : -8    Input : Negative number
# Input : 0    Output : Zero

def checkNum(Num):
    if(Num > 0 ):
            return "Positive number"
    elif(Num < 0):
        return "Negative number"
    else:
         return "Zero"

def main():
    No = int(input("Enter number to check positive or negative :- "))
    Result = checkNum(No)
    print(Result)
    
if __name__ == "__main__":
    main()
