#8. Write a lambda function using filter() which accepts a list of numbers
# and returns a list of numbers divisible by both 3 and 5.

def Divisable(iValue):
    return list(filter(lambda x : x % 3 == 0 and x % 5==0 ,iValue))

def main():
    data = []
    Size = int(input("Enter size of list :-> "))
    print("Enter number")
    for i in range(Size):
        num = int(input())
        data.append(num)
    print(data)

    iRet = Divisable(data)
    print(iRet)


if __name__ == "__main__":
    main()