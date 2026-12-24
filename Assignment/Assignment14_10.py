# 7 Write a lambda function which accepts three 
# numbers and returns largest number.

maxOfthree = lambda No1,No2,No3 : max(No1,No2,No3)

def main():
    Num1 = int(input("Enter first the number :-> "))
    Num2 = int(input("Enter Second the number :-> "))
    Num3 = int(input("Enter Thired the number :-> "))
    Ret = False

    Ret = maxOfthree(Num1, Num2, Num3)

    if Ret == Num1:
        print("Max of three from given number is Num1",Ret)
    elif Ret == Num2:
        print("Num2 is maximum",Ret)
    else:
        print("Num3 is maximum" ,Ret)
if __name__ == "__main__":
    main()