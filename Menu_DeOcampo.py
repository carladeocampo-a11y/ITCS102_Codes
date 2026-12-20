
choice = ""

while choice != "9":

    print("\n================================")
    print("       ITCS102 PYTHON MENU")
    print("================================")
    print("1. Print and Variables")
    print("2. Arithmetic Operators")
    print("3. User Input")
    print("4. Assignment Operators")
    print("5. Relational and Logical Operators")
    print("6. Conditional Statements")
    print("7. Looping Statements")
    print("8. Lists and Dictionaries")
    print("9. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n--- PRINT AND VARIABLES ---")

        name = "Carla Eunice"
        age = 18
        course = "Bachelor of Science in Information Technology"

        print("Name:", name)
        print("Age:", age)
        print("Course:", course)

    elif choice == "2":

        print("\n--- ARITHMETIC OPERATORS ---")

        a = 55
        b = 5

        print("Addition:", a + b)
        print("Subtraction:", a - b)
        print("Multiplication:", a * b)
        print("Division:", a / b)
        print("Floor Division:", a // b)
        print("Exponentiation:", a ** b)
        print("Modulus:", a % b)

    elif choice == "3":

        print("\n--- USER INPUT ---")

        name = input("Enter your name: ")
        number = int(input("Enter a number: "))

        print("Hello,", name)
        print("Your number is:", number)
        print("The total is:", number + 38)

    elif choice == "4":

        print("\n--- ASSIGNMENT OPERATORS ---")

        total = 0

        n1 = eval(input("Enter first number: "))
        total += n1

        n2 = eval(input("Enter second number: "))
        total -= n2

        n3 = eval(input("Enter third number: "))
        total *= n3

        print("The total is:", total)

    elif choice == "5":

        print("\n--- RELATIONAL AND LOGICAL OPERATORS ---")

        a = 10
        b = 5

        print("a > b:", a > b)
        print("a < b:", a < b)
        print("a >= b:", a >= b)
        print("a <= b:", a <= b)
        print("a == b:", a == b)
        print("a != b:", a != b)

        print("AND:", a > b and b > 0)
        print("OR:", a < b or b > 0)
        print("NOT:", not(a > b))

    elif choice == "6":

        print("\n--- CONDITIONAL STATEMENTS ---")

        age = int(input("Enter your age: "))

        if age >= 1 and age <= 5:
            print("Infant")

        elif age >= 6 and age <= 12:
            print("Kid")

        elif age >= 13 and age <= 19:
            print("Teenager")

        elif age >= 20 and age <= 29:
            print("Early Adulthood")

        elif age >= 30 and age <= 48:
            print("Adult")

        elif age >= 49 and age <= 59:
            print("Advance Adult")

        elif age >= 60 and age <= 150:
            print("Senior")

        else:
            print("Invalid Age")

    elif choice == "7":

        print("\n--- LOOPING STATEMENTS ---")

        print("FOR LOOP")

        for number in range(1, 6):
            print(number)

        print("\nWHILE LOOP")

        count = 1

        while count <= 5:
            print(count)
            count += 1

    elif choice == "8":

        print("\n--- LISTS AND DICTIONARIES ---")

        fruits = ["Apple", "Mango", "Banana"]

        print("Original List:", fruits)

        fruits.append("Orange")
        print("After Append:", fruits)

        fruits.insert(0, "Grapes")
        print("After Insert:", fruits)

        fruits.remove("Banana")
        print("After Remove:", fruits)

        print("\nDICTIONARY")

        fruits_c = {
            "Red": "Apple",
            "Yellow": "Banana",
            "Green": "Mango"
        }

        for x, y in fruits_c.items():
            print("Key:", x, "-- Value:", y)

    elif choice == "9":

        print("\nThank you for using my ITCS102 Python Menu!")

    else:

        print("\nInvalid choice! Please try again.")
