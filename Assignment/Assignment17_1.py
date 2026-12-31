#1.Create on module named as Arithmetic which contains 4 functions as 
# Add() for addition, Sub() for subtraction, Mult() for multiplication 
# and Div() for division. All functions accepts two parameters as 
# number and perform the operation. Write on python program which call 
# all the functions from Arithmetic module by accepting the parameters from user.
import Arithmetic

def main():
    No1 = int(input("Enter first Number :- "))
    No2 = int(input("Enter second Number :- "))

    Add = Arithmetic.Add(No1,No2)
    Sub = Arithmetic.Sub(No1,No2)
    Multi = Arithmetic.Multi(No1,No2)
    Div = Arithmetic.Div(No1,No2)

    print("Addition is",Add)
    print("Substraction is",Sub)
    print("Multiplaction is",Multi)
    print("Division is",Div)


if __name__ == "__main__":
    main()