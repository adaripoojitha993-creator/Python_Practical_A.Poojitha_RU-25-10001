# Functional Data Pipeline & Recursive Toolkit

# Global variable
total_operations = 0


# Function to count operations
def count_operation():
    global total_operations
    total_operations += 1


# 1. Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# 2. Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# 3. Recursive List Sum
def recursive_sum(numbers, index=0):
    if index == len(numbers):
        return 0

    return numbers[index] + recursive_sum(numbers, index + 1)


# 4. Recursive Binary Search
def binary_search(numbers, key, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == key:
        return mid

    elif key < numbers[mid]:
        return binary_search(numbers, key, low, mid - 1)

    else:
        return binary_search(numbers, key, mid + 1, high)


# 5. Default Arguments
def greet(name="Student"):
    print("Hello", name)


# 6. Keyword Arguments
def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)


# 7. Local and Global Scope
def scope_demo():
    local_variable = 100
    print("Local Variable:", local_variable)
    print("Global Operations:", total_operations)


# 8. Data Transformation Pipeline
def data_pipeline(numbers):

    # Remove negative numbers
    clean_numbers = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    even_numbers = list(filter(lambda x: x % 2 == 0, clean_numbers))

    # Apply 10% discount
    discounted = list(map(lambda x: x * 0.90, even_numbers))

    # Calculate square of each number
    squared = list(map(lambda x: x ** 2, even_numbers))

    print("\nOriginal List:", numbers)
    print("After Removing Negatives:", clean_numbers)
    print("Even Numbers:", even_numbers)
    print("After 10% Discount:", discounted)
    print("Squared Values:", squared)


# MAIN MENU
while True:

    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Total Operations")
    print("9. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:

        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        print("Fibonacci Series:")

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()
        count_operation()

    elif choice == 2:

        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        count_operation()

    elif choice == 3:

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        print("List Sum:", recursive_sum(numbers))
        count_operation()

    elif choice == 4:

        numbers = list(map(int, input(
            "Enter sorted numbers separated by spaces: "
        ).split()))

        numbers.sort()

        key = int(input("Enter number to search: "))

        result = binary_search(numbers, key, 0, len(numbers) - 1)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found.")

        count_operation()

    elif choice == 5:

        print("\nDefault Argument Example:")
        greet()

        greet("Poojitha")

        print("\nKeyword Argument Example:")
        student_details(
            age=20,
            course="BTech AIML",
            name="Poojitha"
        )

        count_operation()

    elif choice == 6:

        scope_demo()
        count_operation()

    elif choice == 7:

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        data_pipeline(numbers)
        count_operation()

    elif choice == 8:

        print("Total Operations Executed:", total_operations)

    elif choice == 9:

        print("Program Exited Successfully.")
        print("Total Operations:", total_operations)
        break

    else:

        print("Invalid choice. Please try again.")
