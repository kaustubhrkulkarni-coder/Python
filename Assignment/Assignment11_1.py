#1. Write a program which accepts one number and checks 
# whether it is prime or not. 
# Input: 11 Output: Prime Number
def iSprime(iValue):
        if(iValue > 1 ):
            for i in range(2, iValue ):
                if(iValue % i == 0):
                    return False
                else:
                    return True
        else:
            return False


def main():
    No1 = int(input("Enter number to check Number is prime or not: -> "))
    Ans = False
    Ans = iSprime(No1)
    if(Ans == True):
         print("Number is prime")
    else:
         print("Number is not prime")
if __name__ == "__main__":
    main()