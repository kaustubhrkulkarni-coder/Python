#4.Write a program which contains filter(), map() and reduce() in it. Python application which contains 
# one list of numbers. List contains the numbers which are accepted from user. 
# Filter should filter out all such numbers which are even. Map function will calculate its square. 
# Reduce will return addition of all that numbers.

#Input List = [5, 2, 3, 4, 3, 4, 1, 2, 8, 10] 
#List after filter = [2, 4, 4, 2, 8, 10] 
# List after map = [4, 16, 16, 4, 64, 100] 
# Output of reduce = 204

from functools import reduce
checkEven = lambda x : x % 2 == 0
square = lambda x : x * x
Add = lambda x,y : x + y

    

def main():
    Data = []
    size = int(input("Enter size of List :- "))
    print(f"enter {size} numbers")
    for x in range(size):
        num = int(input())
        Data.append(num)
    print(Data)

   
    fData = list(filter(checkEven,Data))
    mData = list(map(square,fData))
    rData = reduce(Add,mData,0)

    print("fData prime number form list :- ",fData)
    print("multiplaction form list :- ",mData)
    print("Max number form list :- ",rData)

if __name__ == "__main__":
    main()