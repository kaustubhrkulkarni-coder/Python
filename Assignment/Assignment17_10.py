# 10. Write a program which accept number from user and
# return addition of digits in that number. Input : 5187934   Output : 37


def add(no):
    Result = 0
    while(no != 0):
        Result = Result + (no % 10)
        no = no // 10
    return Result

def main():
    num = int(input("enter number :- "))
    Ans = add(num)
    print(Ans)

if __name__ == "__main__":
    main()