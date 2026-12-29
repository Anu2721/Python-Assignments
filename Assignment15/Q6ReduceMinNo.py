#Q5ReduceMinNo.py

from functools import reduce


def main():
    Data = [10, 20, 30, 40, 50]

    MinNo = reduce(lambda No1, No2 : No1 if No1 < No2 else No2, Data)

    print(MinNo)
    

if __name__ == "__main__":
    main()