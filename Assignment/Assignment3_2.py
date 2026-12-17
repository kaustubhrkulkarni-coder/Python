#2. What is the difference between:
    #Function with parameters
    # Function without parameters

# ************ Function with parameters *********
def multi(Val1, val2):
    Ans = 0
    Ans = Val1 * val2
    return Ans

iNo1 = int(input("Enter first number :- "))
iNo2 = int(input("Enter second number :- "))

Ans = multi(iNo1,iNo2)

print("Multiplaction for two number is ", Ans)

# ************ Function withouut parameters *********
def Display():
    print("Error is the part of life take deep breath and try after some time")
    
Display()
# when Display function called above line get printed.