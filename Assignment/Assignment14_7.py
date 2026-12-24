# 7. Write a lambda function which accepts one number and
#  returns True if divisible by 5.

divByFive = lambda No : No % 5 == 0

def main():
    Num = int(input("Enter the number :-> "))
    Ret = False

    Ret = divByFive(Num)

    if Ret == True:
        print("Number divisible by 5")
    else:
        print("Number is not divisible by 5")

if __name__ == "__main__":
    main()