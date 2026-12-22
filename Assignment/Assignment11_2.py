#2.Write a program which accepts one number and prints count
# of digits in that number.
# # Input: 7521 Output: 4

def main():
    Num = int(input("Enter number :-> "))
    #Ans = len(Num)
    #print(Ans)

    count = 0
    while(Num > 0):
        Num = Num // 10
        count = count + 1
    print(count)

if __name__=="__main__":
    main()