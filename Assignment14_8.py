# 8. Write a lambda function which accepts two numbers and returns addition.


addition = lambda No1,No2 : No1 + No2

def main():
    Num1 = int(input("Enter first the number :-> "))
    Num2 = int(input("Enter Second the number :-> "))
    Ret = False

    Ret = addition(Num1, Num2)   
    print("Addition of given number is",Ret)

if __name__ == "__main__":
    main()