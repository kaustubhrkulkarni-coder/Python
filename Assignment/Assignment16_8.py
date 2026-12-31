# 8. Write a program which accept number from user and print that
# number of “*” on screen. Input : 5    Output : * * * * *

def Display(No):
    result = " "
    for i in range(No):
        result = result + "*" + " "
    return result

def main():
    Num = int(input("Enter number :- "))
    result = Display(Num)
    print(result)
    

if __name__ == "__main__":
    main()
        