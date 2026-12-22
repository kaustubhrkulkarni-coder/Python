#2. Write a program which accepts one number and prints its factors. 
# Input: 12 
# Output: 1 2 3 4 6 12

def main():
    Ret = False
    Num = int(input("Enter number to check factor of that numbwer :-> "))
    if(Num < 1):
        print("enter valid number")
        return
    for i in range(1,Num + 1,1):
        if(Num % i == 0):
            print(i)
        
if __name__ == "__main__":
    main()