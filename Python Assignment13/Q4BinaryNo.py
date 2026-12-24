def Binary(No):
    Ans = ""

    while No > 0:
        Digit = No % 2
        Ans = str (Digit) + Ans
        No = No // 2

    print(Ans)

def main():
    No = int(input("Enter number: "))
    Binary(No)

if __name__ == "__main__":
    main()