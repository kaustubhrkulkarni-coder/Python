# 4. Write a lambda function using reduce() which accepts a list of numbers
# and returns the addition of all elements.
from functools import reduce
def Addition(newData):
    return reduce(lambda x ,y : x + y ,newData)
    

def main():
    Data=[]
    Ret = 0
    Size = int(input("enter number :-> "))
    print("Enter ur Number in list ")
    for i in range(Size):
        num=int(input())
        Data.append(num)
    print(Data)

    Ret = Addition(Data)
    print(Ret)


if __name__ == "__main__":
    main()