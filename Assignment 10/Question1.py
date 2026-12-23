def DisplayTable(No):
    Ans = []
    for i in range(1,11):
        Ans.append(No * i)
    print(*Ans)


def main():
    DisplayTable(4)

if __name__ == "__main__":
    main()