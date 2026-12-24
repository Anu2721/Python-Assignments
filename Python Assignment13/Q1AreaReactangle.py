def AreaReactangle(length, width):
    Area = length * width
    print("Area of Reactangle:", Area)

def main():
    length = int(input("Enter length: "))
    width = int(input("Enter width: "))

    AreaReactangle(length, width)
    
if __name__ == "__main__":
    main()