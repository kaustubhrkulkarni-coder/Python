#2.Write a program which contains one lambda function which accepts 
# two parameters and return its multiplication. 
# Input : 4  33 Output : 12 Input : 6 3 Output : 18 

multi = lambda n1, n2 : n1*n2

def main():
    num1 = int(input("enter 1sat number :- "))
    num2 = int(input("enter 2ns number :- "))

    Ans = multi(num1, num2)
    print("multiplication of given 2 number is :- ", Ans)


if __name__ == "__main__":
    main()