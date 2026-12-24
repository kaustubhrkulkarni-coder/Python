# 6. Write a lambda function which accepts one number and
# returns True if number is odd otherwise False.

checkOdd = lambda No : No % 2 == 1

def main():
    Num = int(input("Enter the number :-> "))
    Ret = False

    Ret = checkOdd(Num)

    if Ret == True:
        print("Number is Odd")
    else:
        print("Number is Even")

if __name__ == "__main__":
    main()