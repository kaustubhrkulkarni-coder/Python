# 1. Write a lambda function using map() which accepts a list of numbers 
# and returns a list of squares of each number.
# def newData(NewData):
#     DataNew = list()
#     for i in range(len(NewData)):
#             sqar = NewData[i] * NewData[i]
#             DataNew.append(sqar)
#     return DataNew
def newData(DataNew):
    return list(map(lambda x: x * x, DataNew))

def main():
    Data = list()
    
    Ret = " "
    size = int(input("Enter how many number U want to enter,Size :- "))

    print("Enter Number :- > ")
    for i in range(size):
        Num = int(input())
        Data.append(Num)
    print(Data)

    Ret = newData(Data)
    print(Ret)
   
if __name__ == "__main__":
    main()