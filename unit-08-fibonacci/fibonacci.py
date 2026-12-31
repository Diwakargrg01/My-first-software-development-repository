# Fibonacci numbers using recursion
import time

MAX_NUMBER = 35


def fibonacci(n):
    # Base case: stops the recursion
    if n <= 1:
        return n
    # Recursive case: add the two previous numbers
    return fibonacci(n - 1) + fibonacci(n - 2)


def fast_fibonacci(n, saved):
    if n <= 1:
        return n
    # Only calculate a number if it has not been saved already
    if n not in saved:
        saved[n] = fast_fibonacci(n - 1, saved) + fast_fibonacci(n - 2, saved)
    return saved[n]


print("Fibonacci Calculator")

try:
    number = int(input(f"Enter a number (0-{MAX_NUMBER}): "))

    if number < 0 or number > MAX_NUMBER:
        print(f"The number must be from 0 to {MAX_NUMBER}.")
    else:
        start = time.perf_counter()
        result = fibonacci(number)
        simple_time = time.perf_counter() - start

        start = time.perf_counter()
        fast_fibonacci(number, {})
        fast_time = time.perf_counter() - start

        print(f"Fibonacci number {number} is {result}")
        print(f"Simple recursion: {simple_time:.6f} seconds")
        print(f"With saved results: {fast_time:.6f} seconds")

except ValueError:
    print("Please enter a whole number.")

input("Press Enter to exit.")
