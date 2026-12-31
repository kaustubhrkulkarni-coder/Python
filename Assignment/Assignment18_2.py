#2.Write a program which accept N numbers from user and store it into List.
# Return Maximum number from that List.
# Input : Number of elements : 7 Input Elements : 13 5 45 7 4 56 34
# Output : 56

def maxmimum(Data):
    maxnum= 0
    for i in range(0, len(Data),1):
        if Data[i]> maxnum:
            maxnum = Data[i]        
    return maxnum

        
def main():
    Data = []
    size = int(input("Enter size of data : "))
    print(f"Please enter {size} numbers")

    for i in range(0 ,size,1):
        num = int(input())
        Data.append(num)
    print(Data)
   
    maxi = maxmimum(Data)
    print("max number is ", maxi)


if __name__ == "__main__":
    main()