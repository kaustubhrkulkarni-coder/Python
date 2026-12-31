#3. Write a program which contains one function named as Add() 
# which accepts two numbers from user and return addition of 
# that two numbers. Input : 11    5   Output : 16 

def Add(A,B):
    sum = 0
    sum = A + B
    return sum

def main():
    No1 = int(input("Enter First number :- "))
    No2 = int(input("Enter 2nd number :- "))

    Sum = Add(No1,No2)
    print("Addition for Tow number is ",Sum)

if __name__ == "__main__":
    main()