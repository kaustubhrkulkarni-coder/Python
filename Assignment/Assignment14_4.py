# 4. Write a lambda function which accepts two numbers and returns minimum number.
min = lambda No1,No2 : No1 < No2
def main():
    Num1 = int(input("Enter first Number :-> "))
    Num2 = int(input("Enter 2nd Number :-> "))
    Ret = False

    Ret = min(Num1, Num2)

    if Ret == True:
        print("Num1 is minmum than Num2")
    else:
        print("Num2 is minmum Than Num1")

if __name__ == "__main__":
    main()