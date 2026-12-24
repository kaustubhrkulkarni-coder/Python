# 2 Write a lambda function which accepts one number and returns cube of that number.
cubeNo = lambda iValue : iValue * iValue * iValue

def main():
    Num = int(input("Enter number to return cube :-> "))
    Ret = 0
    Ret = cubeNo(Num)
    print("cube of given number is",Ret)
if __name__=="__main__":
    main()