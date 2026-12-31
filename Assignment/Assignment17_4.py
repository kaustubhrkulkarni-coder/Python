# 4.Write a program which accept one number form user and 
# return addition of its factors. Input : 12  Output : 16  (1+2+3+4+6) 
def factor(No):
    Result  = 0
    for i in range(1, No,1):
        if (No % i) == 0:
            Result = Result + i
            print(Result, end=" ")
    return Result

def main():
    num = int(input("Enter the number :- "))
    
    Ans = factor(num)
    print(Ans)


if __name__ =="__main__":
    main()