def AreaCircle(Radius):
    Area = 3.14 * Radius * Radius       
    print("Area of Circle: ", Area)

def main():
    Radius = float(input("Enter radius: "))
    AreaCircle(Radius)

if __name__ == "__main__":
    main()