#3.Write a program which contains filter(), map() and reduce() in it. 
# Python application which contains one list of numbers. 
# List contains the numbers which are accepted from user. Filter should filter 
# out all such numbers which greater than or equal to 70 and less than or equal
# to 90. Map function will increase each number by 10. Reduce will return 
# product of all that numbers.

from functools import reduce
sortnum = lambda x : x >= 70 and x <= 90
addTen = lambda x : x + 10
multi = lambda x,y : x * y

def main():
    size = int(input("Enter how many number U want to enter :- "))
    Data = [] # you can use list() also in place of []
    print(f"Enter {size} numbers")
    for i in range(size):
        num = int(input())
        Data.append(num)
    print(Data)

    filterList = list(filter(sortnum,Data))
    mapList = list(map(addTen,filterList))
    reduceList = reduce(multi,mapList,1)

    print("list after filter :- ", filterList)
    print("list after Map :- ", mapList)
    print("list after reduce :- ", reduceList)


if __name__ == "__main__":
    main()