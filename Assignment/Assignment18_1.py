#1.Write a program which accept N numbers from user and store it into List.
# Return addition of all elements from that List.
# Input : Number of elements : 6 Input Elements : 13 5 Output : 130 45 7 4 56

def main():
    Data = list()
    size = int(input("Enter Size number : - "))
    print(f"Enter {size} numbers :- ")
    for i in range(size):
        num = int(input())
        Data.append(num)
    print(Data)
    Add = 0
    for i in range(0,len(Data),1):
        Add = Add + Data[i]
    print(Add)

if __name__ == "__main__":
    main()
