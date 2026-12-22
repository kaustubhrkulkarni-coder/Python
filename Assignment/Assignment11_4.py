#4. Write a program which accepts one number and prints
# reverse of that number.
# Input: 123 Output: 321

def reverse(iValue):
    sum = ""
    while iValue > 0:
            
            digit = iValue % 10
            print("Digit is * :- >",str(digit))
            iValue = iValue // 10
            sum = str(sum) + str(digit)
            print(sum)

    print(sum)
    return sum

def main():
    num = int(input("enter your number :-> "))
    Ret = reverse(num)
    print("final sum is ", Ret)

if __name__ == "__main__":
    main()