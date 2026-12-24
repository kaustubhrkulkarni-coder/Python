# 3. Write a lambda function using filter() which accepts a list of numbers
# and returns a list of odd numbers.
def checkOdd(oddNum):
    return list(filter(lambda x : x % 2 == 1, oddNum))

def main():
    Size = int(input("Enter length of Data :-> "))
    Data = list()
    oddNum = list()
    Ret = 0
    print("enter numbers")

    for i in range(Size):
        num = int(input())
        Data.append(num)
    print(Data)

    Ret = checkOdd(Data)
    print(Ret)

if __name__ == "__main__":
    main()

