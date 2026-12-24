# 9. Write a lambda function using reduce() which accepts a list of numbers 
# and returns the product of all elements.
from functools import reduce
def product(iValue):
    return reduce(lambda x,y : x*y,iValue)
def main():
    Data = []
    size = int(input("Enter size number :-> "))
    print("enter Number as per given size")
    for i in range(size):
        num = int(input())
        Data.append(num)
    print(Data)

    iRet = product(Data)

    print(iRet)

if __name__ == "__main__":
    main()