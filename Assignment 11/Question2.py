#Count the digits in a number

def CountsDigits(No):
    Count = 0

    while No > 0:
        No = No // 10
        Count = Count + 1

    print(Count)

def main():
    No = int (input("Enter number: "))
    CountsDigits(No)

if __name__ == "__main__":
    main()