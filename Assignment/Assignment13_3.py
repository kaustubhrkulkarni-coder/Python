# 3. Write a program which accepts one number and
# checks whether it is perfect number or not.
def perfact(iValue):
        sum = 0
        for i in range(1, iValue, 1):
            if(iValue % i == 0):
                sum = sum + i
    
        if( sum == iValue):
            return True
        else:
            return False

def main():
    Num = int(input("Enter number to check it is perfact or not :- > "))
    Ret = False
    Ret = perfact(Num);
    if(Ret == True):
         print("Number is perfact")
    else:
         print("Number is Not perfact")

   

if __name__ == "__main__":
    main()