from functools import reduce

def main():
    
    Data = [1, 2, 3, 4]

    Add = reduce(lambda A, B : A + B, Data)

    print(Add)


if __name__ == "__main__":
    main()