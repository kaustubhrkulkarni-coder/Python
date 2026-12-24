# 10.Write a lambda function using filter() which accepts a list of numbers 
# and returns the count of even numbers

def product(iValue):
    iCount = 0
    evenNum = list(filter(lambda x : x % 2 == 0,iValue))
    iCount = len(evenNum)
    return iCount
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