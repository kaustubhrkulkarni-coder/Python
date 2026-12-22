#3. Write a program which accepts one number and prints sum of digits. 
# Input: 123 Output: 6

def summation(iValue):
    sum = 0
    digit = 0
    
    while iValue > 0:
            digit = iValue % 10
            iValue = iValue // 10
            
            print("number is * :- >",iValue)
            print("Digit is * :- >",digit)
            sum = sum + digit
            print("Sum is # :->", sum)
    return sum


def main():
    num = int(input("enter your number :-> "))
    Ret = summation(num)
    print("final sum is", Ret)

if __name__ == "__main__":
    main()