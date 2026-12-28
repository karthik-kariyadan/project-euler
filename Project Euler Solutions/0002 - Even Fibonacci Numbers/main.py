"""
Project Euler Problem 2: Even Fibonacci Numbers

Problem Description:
By considering the terms in the Fibonacci sequence whose values do not exceed four million, find the sum of the
even-valued terms

Approach:
Iteratively generates every term with a value less than MAX_NUM, only adding even ones to the total
Used to use @cache and recursion to store previously-calculated values, so it doesn't have to be re-calculated each time
Switched to iteration straight in the main definition to check each term directly

Time Complexity:
O(log(n)), where n is MAX_NUM, as we check every exponentially growing terms whose values are than MAX_NUM

Space Complexity:
O(1), as we only store the previous two values rather than every previously calculated value like with @cache
"""

MAX_NUM = 4_000_000


def main() -> None:
    total = 0
    previous, current = 1, 1

    while current <= MAX_NUM:
        total += current if current % 2 == 0 else 0
        previous, current = current, previous + current

    print(total)


if __name__ == "__main__":
    main()
