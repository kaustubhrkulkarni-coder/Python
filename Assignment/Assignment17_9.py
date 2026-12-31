#9. Write a program which accept number from user and 
# return number of digits in that number. 
# Input : 5187934   Output : 7 


def main():
    num = int(input("Enter number :- "))
    Result = len(str(abs(num)))
    print(Result)


if __name__ == "__main__":
    main()