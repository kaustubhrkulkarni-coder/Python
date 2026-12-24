# 5. Write a lambda function which accepts one number and
# returns True if number is even otherwise False.

checkEven = lambda No : No % 2 == 0

def main():
    Num = int(input("Enter the number :-> "))
    Ret = False

    Ret = checkEven(Num)

    if Ret == True:
        print("Number is even")
    else:
        print("Number is odd")

if __name__ == "__main__":
    main()