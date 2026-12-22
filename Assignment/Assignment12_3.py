#3. Write a program which accepts two numbers and prints
#addition, subtraction, multiplication and division.

def calculator(iValue1, iValue2):
    Add = iValue1 + iValue2
    print("Addition is :-> ",Add)

    Substract = iValue1 - iValue2
    print("Substraction is :-> ",Substract)

    Multi = iValue1 * iValue2
    print("Multiplection is :-> ",Multi)

    Div = iValue1 / iValue2
    print("Division is :-> ",Div)

def main():
    No1 = int(input("Enter first number :-> "))
    No2 = int(input("Enter 2nd number :-> "))

    calculator(No1,No2)
    
if __name__ == "__main__":
    main()