#Check whether a number is prime or not 

def ChkPrime(No):
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:

            print("Prime number")

    else:

            print("not a prime number")

def main():
    No = int(input("Enter number: "))
    ChkPrime(No)

if __name__ == "__main__":
    main()