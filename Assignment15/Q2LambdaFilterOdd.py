def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    Odd = list(filter(lambda No : No % 2 == 1, Data))

    print(Odd)

if __name__ == "__main__":
    main()