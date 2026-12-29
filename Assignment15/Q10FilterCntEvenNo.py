def main():
    
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    Even = list(filter(lambda No: No % 2 == 0, Data))

    Count = len(Even)

    print(Count)

if __name__ == "__main__":
    main()

