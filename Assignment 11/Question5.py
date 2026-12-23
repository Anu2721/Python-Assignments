#Check whether a number is palindrome or Not

def ChkPalindrome(No):
    temp = No 
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    if temp == Rev:
        print("Palindrome")

    else:

        print("Not a Palindrome")

def main():
    No = int (input("Enter number: "))
    ChkPalindrome(No)

if __name__ == "__main__":
    main()
