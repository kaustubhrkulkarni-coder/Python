#1.What is a user defined function?
#Write a function to accept two numbers and return their multiplication.

# Ans:- Function is block of code which perform specific task.
        # we can reuse this function by calling function name
        # function created by programmer is called user define function

def multi(Val1, val2):
    Ans = 0
    Ans = Val1 * val2
    return Ans


iNo1 = int(input("Enter first number :- "))
iNo2 = int(input("Enter second number :- "))

Ans = multi(iNo1,iNo2)

print("Multiplaction for two number is ", Ans)