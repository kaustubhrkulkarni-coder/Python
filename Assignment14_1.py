# 1. Write a lambda function which accepts one number and returns square of that number.

squarRoot = lambda iValue : iValue * iValue

def main():
    Num = int(input("Enter Number :- > "))
    Ret = 0

    Ret = squarRoot(Num)
    print(Ret)
if __name__ == "__main__":
    main()