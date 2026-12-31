#4.Write a program which accept N numbers from user and store it into List. 
# Accept one another number from user and return frequency of that number from List. 
# Input : Number of elements : 11 Input Elements : 13 5 45 7 4 56 5 34 2 5 65
# Element to search : 5 
# Output : 3 

def freq(Data):   
    count = 0
    freq = int(input("Enter number to find frequency"))
    for i in range(0, len(Data),1):
        if Data[i] == freq:
            count = count + 1
            freq = Data[i]
    return count

        
def main():
    Data = []
    size = int(input("Enter size of data : "))
    print(f"Please enter {size} numbers")

    for i in range(0 ,size,1):
        num = int(input())
        Data.append(num)
    print(Data)
   
    frequency = freq(Data)
    print("frequency of number is ", frequency)


if __name__ == "__main__":
    main()