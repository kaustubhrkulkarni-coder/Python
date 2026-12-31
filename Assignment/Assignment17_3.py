# 3. Write a program which accept one number 
# from user and return its factorial. Input : 5 Output : 120 

def Factorial(no):
    Result  = 1
    for i in range(1 ,no+1, 1):
        Result = Result * i
    return Result
def main():
    num = int(input("Enter number for factorial :- "))
    Ans = Factorial(num)
    print("factorial of number is ",Ans)
if __name__ =="__main__":
    main()