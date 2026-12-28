"""
Project Euler Problem 1: Multiples of 3 or 5

Problem Description:
Find the sum of all the multiples of 3 or 5 below 1000.

Approach:
Generator expression iterates through every number below the maximum number and checking if it's a multiple of 3 or 5

Time Complexity:
O(n), where n is MAX_NUM, as it iterates through every natural number less than the maximum number

Space Complexity:
O(1) as the generator processes each number individually without storing the multiples in a separate collection
"""

MAX_NUM = 1_000

def main() -> None:
    print(sum(num for num in range(MAX_NUM) if num % 3 == 0 or num % 5 == 0))


if __name__ == "__main__":
    main()
