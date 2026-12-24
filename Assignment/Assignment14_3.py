# 3 Write a lambda function which accepts two numbers and returns maximum number.
max = lambda No1,No2 : No1 > No2

def main():
    Num1 = int(input("Enter first number :-> "))
    Num2 = int(input("Enter 2nd number :-> "))
    Ret = False

    Ret = max(Num1,Num2)

    if Ret == True:
         print("Num1 is max than Num2")
    else:
         print("Num2 is Max than Num1")

if __name__ == "__main__":
    main()