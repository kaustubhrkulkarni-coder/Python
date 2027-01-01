#5.Write a program which contains filter(), map() and reduce() in it. Python application which contains 
# one list of numbers. List contains the numbers which are accepted from user. Filter should filter out
# all prime numbers. Map function will multiply each number by 2. Reduce will return Maximum number from 
# that numbers. (You can also use normal functions instead of lambda functions).
#Input List = [2, 70 , 11, 10, 17, 23, 31, 77] 
# List after filter = [2, 11, 17, 23, 31] 
# List after map = [4, 22, 34, 46, 62] 
# Output of reduce = 62 

from functools import reduce
multi = lambda x : x * 2
maxFromData = lambda x,y : x if x > y else y
def checkPrime(num):
    if num <=1:
       return False
    for i in range(2,num):
        if num % i == 0:
            return False
       
    return True
    

def main():
    Data = []
    size = int(input("Enter size of List :- "))
    print(f"enter {size} numbers")
    for x in range(size):
        num = int(input())
        Data.append(num)
    print(Data)

   
    fData = list(filter(checkPrime,Data))
    mData = list(map(multi,fData))
    rData = reduce(maxFromData,mData,1)

    print("fData prime number form list :- ",fData)
    print("multiplaction form list :- ",mData)
    print("Max number form list :- ",rData)

if __name__ == "__main__":
    main()