# 5.Write a program which accept one number for user and check whether 
# number is prime or not. Input : 5 Output : It is Prime Number 
def prime(no):
    for i in range(2,no,1):
        if no % i == 0:
            return False

def main():
        num = int(input("Enter number :- "))
        Ans = False
        Ans = prime(num)
        if(Ans == False):
            print("Number is not prime")
        else:
            print("Number is prime")

if __name__=="__main__":
      main()