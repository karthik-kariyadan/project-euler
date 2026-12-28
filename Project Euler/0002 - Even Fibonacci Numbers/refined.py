"""
Project Euler Problem 2: Even Fibonacci Numbers

Refined Approach:
Finds the exact maximum term we use before the value exceeds MAX_NUM (in this case 34)
This doesn't make the code any more efficient, but rather was me experimenting with Binet's formula:
F(n) = (phi ** n - (phi - 1) ** n) / sqrt(5)
Re-arranging for n, we get n = log_base_phi((F(n) * sqrt(5) + sqrt(5 * F(n) ** 2 - 4)) / 2)
Rounding this down, we find our maximum term with a value below MAX_NUM

I also updated the fibonacci calculation to use Binet's formula as well to make it O(1) time complexity

Observe the parity of the fibonacci sequence: Odd, Odd, Even, Odd, Odd, Even, ...
We can see every third term is even
Because the sum of the first n Fibonacci numbers equals F(n+2) - 1, and that each even term is the sum of the two odd
terms right before it, the even terms make up exact half of the total sum up to any even term

NOTE: Technically, the even fibonacci numbers follow their own recurrence relationship of:
E(n) = 4 * E(n - 1) + E(n - 2), where E(1) = 2, and E(2) = 8
This means we could use the same code from main.py but with this new recurrence relationship to avoid checking odd terms
However, this runs in O(log(n)) time because we still have to individually add every even term below MAX_NUM

Time Complexity:
O(1), as Binet's formula runs in constant time no matter the input term

Space Complexity:
O(1), as we now don't store any previous terms
"""

from math import sqrt, log

MAX_NUM = 4_000_000
PHI = (1 + sqrt(5)) / 2


def fibonacci(num: int) -> int:
    return int((PHI ** num - (1 - PHI) ** num) // sqrt(5))


def main() -> None:
    max_term = int(log((MAX_NUM * sqrt(5) + sqrt(5 * MAX_NUM ** 2 - 4)) / 2, PHI))
    largest_even_index = max_term - (max_term % 3)
    print((fibonacci(largest_even_index + 2) - 1) // 2)


if __name__ == "__main__":
    main()
