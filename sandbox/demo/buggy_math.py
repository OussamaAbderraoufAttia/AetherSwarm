"""A module for mathematical utility functions like factorial and prime checking."""

import math

def calculate_factorial(n: int) -> int:
    """
    Calculates the factorial of a non-negative integer.

    Args:
        n: The non-negative integer.

    Returns:
        The factorial of n.

    Raises:
        TypeError: If n is not an integer.
        ValueError: If n is a negative integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input 'n' must be an integer.")
    if n < 0:
        raise ValueError("Input 'n' must be a non-negative integer.")

    # Base cases for factorial: 0! = 1 and 1! = 1
    if n == 0 or n == 1:
        return 1
    
    # Recursive step: n! = n * (n-1)!
    return n * calculate_factorial(n - 1)

def is_prime(n: int) -> bool:
    """
    Checks if a given integer is a prime number.

    Args:
        n: The integer to check.

    Returns:
        True if n is a prime number, False otherwise.

    Raises:
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Input 'n' must be an integer.")

    # Prime numbers are natural numbers greater than 1.
    # Numbers less than 2 (0, 1, negative numbers) are not prime.
    if n < 2:
        return False

    # Optimize by checking divisors only up to the square root of n.
    # If n has a divisor greater than its square root, it must also have one smaller.
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

if __name__ == "__main__":
    print(f"Factorial of 5: {calculate_factorial(5)}")
    print(f"Is 7 prime? {is_prime(7)}")
    print(f"Is 10 prime? {is_prime(10)}")
    print(f"Is 1 prime? {is_prime(1)}")
    print(f"Is 0 prime? {is_prime(0)}")
    print(f"Is 2 prime? {is_prime(2)}")