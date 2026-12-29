#Q7FilterGetStr.py


def main():

    Data = ["Jay", "Ganesh", "JayJay", "Ganeshay Namah"]

    Result = list(filter(lambda Str: len(Str) > 6, Data))

    print(Result)

if __name__ == "__main__":
    main()