#1.Write a program which contains one lambda function which accepts 
# one parameter and return  power of two. 
# Input : 4  Input : 6  
# Output : 16 Output : 64 

#powOfTwo = lambda n : n*n # Multiplication
powOfTwo = lambda n : n**2 # Exponentiation
def main():

    num = int(input("Enter the number to calculate power of 2 : "))

    Ans = powOfTwo(num)
    print(f"power of 2 of {num} is: - ", Ans)

if __name__ == "__main__":
    main()