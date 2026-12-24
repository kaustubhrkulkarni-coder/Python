# 7. Write a lambda function using filter() which accepts a list of strings 
# and returns a list of strings having  greater than 5.
from functools import reduce
def Maxlength(newData):
   
    lLength = list(filter(lambda x : len(x) > 5 ,newData))

    return lLength
    

def main():
    Data=[]
    Size = int(input("enter number :-> "))
    print("Enter ur Number in list ")
    if Size > 0:
        for i in range(Size):
            words = input()
            Data.append(words)
        print(Data)
    else:
        return

    Ret = Maxlength(Data)
    print("Max length is ", Ret)


if __name__ == "__main__":
    main()