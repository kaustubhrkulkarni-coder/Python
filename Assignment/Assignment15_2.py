#2. Write a lambda function using filter() which accepts a list of numbers 
# and returns a list of even numbers.
def checkEven(DataEven):
    return list(filter(lambda x : x % 2 == 0,DataEven))

def main():
    Data = list()
    DataEven = list()
    Ret = 0
    Size = int(input("Enter how many No. U Want to enter :-> "))
    print("Enter number")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)
    print(Data)

    Ret = checkEven(Data)
    print(Ret)
    # for i in range(len(Data)):
    #     if((Data[i] % 2 == 0) == True):
    #         DataEven.append(Data[i])
    # print(DataEven)
if __name__ == "__main__":
    main()