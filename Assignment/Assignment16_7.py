#7. Write a program which contains one function that accept one number 
# from user and returns true if number is divisible by 5 
# otherwise return false. Input : 8    Output : False 

def divByFive(No):
    if No % 5 == 0:
        return True
    else:
        return False

def main():
    Num = int(input("Enter number :- "))

    Result = False
    Result = divByFive(Num)
    if Result == True:
        print(Result)
    else:
        print(Result)


if __name__ == "__main__":
    main()