#Write a lambda function using reduce() which accepts a list of numbers 
# and returns the maximum element.
from functools import reduce
def Addition(newData):    
    print("New data is ",newData)
    maxNum = reduce(lambda x ,y : x if x > y else y ,newData)

    return maxNum
    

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

    Ret = Addition(Data)
    print("Maximum number is ", Ret)


if __name__ == "__main__":
    main()