# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global variable


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return recursive_binary_search(values, target, low, middle - 1)
    return recursive_binary_search(values, target, middle + 1, high)


def describe_number(number, message="Number"):
    global operation_count
    operation_count += 1
    print(message + ":", number)


def find_details(name, *, course):
    print(f"Student {name} is enrolled in {course}.")


def main():
    global operation_count
    while True:
        print("\n===== RECURSIVE TOOLKIT =====")
        print("1. Fibonacci sequence")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search (sorted list)")
        print("5. Lambda / filter / map pipeline")
        print("6. Demonstrate arguments and scope")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            n = int(input("How many Fibonacci terms? "))
            if n < 0 or n > 20:
                print("Enter a value from 0 to 20.")
            else:
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Enter a non-negative integer: "))
            if n < 0 or n > 100:
                print("Enter a value from 0 to 100.")
            else:
                print("Factorial:", factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Enter value to search for: "))
            position = recursive_binary_search(values, target)
            print("Sorted list:", values)
            print("Found at index:" if position != -1 else "Value not found. Index:", position)
        elif choice == "5":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean_values = list(filter(lambda x: x >= 0, values))
            even_values = list(filter(lambda x: x % 2 == 0, clean_values))
            squared_values = list(map(lambda x: x ** 2, even_values))
            discounted_values = list(map(lambda x: round(x * 0.90, 2), clean_values))
            print("Non-negative values:", clean_values)
            print("Even values:", even_values)
            print("Squared even values:", squared_values)
            print("Values after 10% discount:", discounted_values)
        elif choice == "6":
            value = int(input("Enter a number: "))
            describe_number(value)  # Default argument
            describe_number(value, message="Your value")  # Keyword argument
            find_details("Busra", course="Python")
            print("Global operation count:", operation_count)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
