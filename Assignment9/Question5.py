def chkDivisible(No):

    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5 ")

    else:

        print("Not divisible by 3 and 5 ")

def main():
    chkDivisible(15)

if __name__ == "__main__":
    main()