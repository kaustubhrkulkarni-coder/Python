#3.Write a program which accept N numbers from user and store it into List.
# Return Minimum number from that List. Input : Number of elements : 4
# Input Elements : 13 5 45 7
# Output : 5

def minimum(Data):   
    mininum = Data[0]
    for i in range(0, len(Data),1):
        if Data[i]< mininum:
            mininum = Data[i]    
    return mininum

        
def main():
    Data = []
    size = int(input("Enter size of data : "))
    print(f"Please enter {size} numbers")

    for i in range(0 ,size,1):
        num = int(input())
        Data.append(num)
    print(Data)
   
    mini = minimum(Data)
    print("mini number is ", mini)


if __name__ == "__main__":
    main()