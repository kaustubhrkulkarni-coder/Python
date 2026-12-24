#Write a lambda function using reduce() which accepts a list of numbers 
# and returns the maximum element.
from functools import reduce
def MinNum(newData):
   
    MinValue= reduce(lambda x ,y : x if x < y else y ,newData)

    return MinValue
    

def main():
    Data=[]
    Size = int(input("enter number :-> "))
    print("Enter ur Number in list ")
    if Size > 0:
        for i in range(Size):
            num=int(input())
            Data.append(num)
        print(Data)
    else:
        return

    Ret = MinNum(Data)
    print("Minium number is ", Ret)


if __name__ == "__main__":
    main()