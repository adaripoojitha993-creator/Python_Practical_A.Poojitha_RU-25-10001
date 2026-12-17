# Menu-Driven Number Theory & Pattern Suite :-

while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice == 1:
        num = int(input("Enter a number: "))

        # Prime Check
        if num > 1:
            prime = True
            for i in range(2, num):
                if num % i == 0:
                    prime = False
                    break

            if prime:
                print(num, "is a Prime Number")
            else:
                print(num, "is not a Prime Number")
        else:
            print("Not a Prime Number")

        # Prime Factors
        print("Prime Factors are:")
        n = num
        if n > 1:
            for i in range(2, n + 1):
                while n % i == 0:
                    print(i, end=" ")
                    n = n // i
        else:
            print("Not defined for numbers less than 2")
        print()

    elif choice == 2:
        num = int(input("Enter a number: "))

        # Armstrong Check
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total = total + digit ** digits
            temp = temp // 10

        if total == num and num >= 0:
            print(num, "is an Armstrong Number")
        else:
            print(num, "is not an Armstrong Number")

        # Palindrome Check
        original = num
        reverse = 0

        while num > 0:
            digit = num % 10
            reverse = reverse * 10 + digit
            num = num // 10

        if original >= 0 and original == reverse:
            print(original, "is a Palindrome")
        else:
            print(original, "is not a Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        # GCD using Euclidean Algorithm
        x = a
        y = b

        while y != 0:
            x, y = y, x % y

        gcd = abs(x)

        # LCM using arithmetic operators
        if a == 0 or b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        # Numeric Pyramid
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        print("Future option is under development.")
        pass

    elif choice == 6:
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
