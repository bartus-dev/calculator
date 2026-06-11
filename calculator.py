def addition(x, y):
    return x + y

def subtraction(x, y):
    return x - y

def multiplication(x, y):
    return x * y

def division(x, y):
    if y == 0:
        return "Can't divide by 0!"
    return x / y

def exponentiation(x, y):
    return x ** y

def nth_root(x, y):
    if y == 0:
        return "Root degree cannot be 0!"
    return x ** (1 / y)

while True:
    print()
    print("SIMPLE PYTHON CALCULATOR\n")
    print("Choose an option from below")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Nth root")
    print()

    try:
        choice = int(input("Type your choice here: "))

        if choice < 1 or choice > 6:
            print("Incorrect selection! Please choose 1-6.")
            continue




        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))

        match choice:
            case 1:
                print(f"Result: {addition(num1, num2)}")
            case 2:
                print(f"Result: {subtraction(num1, num2)}")
            case 3:
                print(f"Result: {multiplication(num1, num2)}")
            case 4:
                print(f"Result: {division(num1, num2)}")
            case 5:
                print(f"Result: {exponentiation(num1, num2)}")
            case 6:
                print(f"Result: {nth_root(num1, num2)}")

    except ValueError:
        print("It's not a number")

    continue_choice = input("Do another calculation? (y/n): \n").lower()
    if continue_choice != "y":
        print("Goodbye!")
        break