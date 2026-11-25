
print("WELCOME TO DATA ANALYZER")

data = []

while True:
    print("\nMENU")
    print("1. Input Data")
    print("2. Display Data")
    print("3. Factorial")
    print("4. Filter Data")
    print("5. Sort Data")
    print("6. Display Dataset Statistics")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n1. Input 1D List")
        print("2. Input 2D List")

        choice = input("Enter your choice: ")

        data = []

        if choice == "1":
            userdata = input("Enter numbers separated by space: ").split()

            for value in userdata:
                data.append(int(value))

            print("Data:", data)

        elif choice == "2":
            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))

            for i in range(rows):
                userdata = input("Enter row: ").split()
                row = []

                for value in userdata:
                    row.append(int(value))

                data.append(row)

            flat_data = []

            for row in data:
                for value in row:
                    flat_data.append(value)

            data = flat_data

            print("Data:", data)

        else:
            print("Invalid input!")

    elif choice == "2":
        if len(data) == 0:
            print("No data available. Enter data first.")

        else:
            print("Your data:", data)

            def summary(values):
                print("Total elements:", len(values))
                print("Minimum:", min(values))
                print("Maximum:", max(values))
                print("Sum:", sum(values))
                print("Average:", sum(values) / len(values))

            summary(data)

    elif choice == "3":
        def factorial(n):
            fact = 1

            if n < 0:
                return "Factorial is not possible"

            while n > 1:
                fact = fact * n
                n = n - 1

            return fact

        num = int(input("Enter a number: "))
        print("Factorial:", factorial(num))

    elif choice == "4":
        if len(data) == 0:
            print("No data available. Enter data first.")

        else:
            user_value = int(input("Enter the minimum value: "))

            my_list = list(filter(lambda x: x >= user_value, data))

            print("Filtered data:", my_list)

    elif choice == "5":
        if len(data) == 0:
            print("No data available. Enter data first.")

        else:
            print("1. Ascending Order")
            print("2. Descending Order")

            choice = input("Enter your choice: ")

            if choice == "1":
                data.sort()
                print("Sorted data:", data)

            elif choice == "2":
                data.sort(reverse=True)
                print("Sorted data:", data)

            else:
                print("Invalid choice!")

    elif choice == "6":
        if len(data) == 0:
            print("No data available. Enter data first.")

        else:
            def statistics(values):
                minimum = min(values)
                maximum = max(values)
                total = sum(values)
                average = total / len(values)

                return minimum, maximum, total, average

            minimum, maximum, total, average = statistics(data)

            print("Minimum:", minimum)
            print("Maximum:", maximum)
            print("Sum:", total)
            print("Average:", average)

    elif choice == "7":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.")

print("Thank you for using Data Analyzer!")
