#5.Write a program which accept N numbers from user and store it into List. 
# Return addition of all prime numbers from that List. Main python file accepts 
# N numbers from user and pass each number to ChkPrime() function which is 
# part of our user defined module named as MarvellousNum. 
# Name of the function from main python file should be ListPrime(). 
# Input : Number of elements : 11 
# Input Elements : 13 5 45 7 4 56 10 34 2 5 8 
# Output : 32 (13 + 5 + 7 +2 + 5)

import MarvellousNum


def main():
    Data =[]
    size = int(input("enter size :- "))
    print(f"enter {size} numbers in Data:- ")
    for i in range(size):
        num = int(input())
        Data.append(num)
    Ans = MarvellousNum.ChkPrime(Data)

    print(Ans)
        
if __name__=="__main__":
    main()