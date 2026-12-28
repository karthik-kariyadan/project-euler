"""
Project Euler Problem 1: Multiples of 3 or 5

Refined Approach:
I now use the Gauss' Summation Formula that states the sum of all natural numbers less than n is n * (n + 1) // 2

If we want to add 3, 6, 9, 12, 15, we can divide each term by 3 to get 1, 2, 3, 4, 5
We can then find the sum of the first 5 natural numbers as 5 * 6 // 2 = 15
We then multiply this result by 3 to get back to the original sum

We can use this method to find the sum of multiples of 3 and 5
However, this would add multiples of 15 (3 * 5) twice, so we subtract the sum of multiples of 15
This quite nicely mirrors the formula: P(A or B) = P(A) + P(B) - P(A and B), but really is a trivial example of the
inclusion-exclusion principle, which I apply shortly

I have made the tuple MULTIPLES allow for as many multiples as you'd like for future-proofing
This uses the aforementioned inclusion-exclusion principle
Say MULTIPLES was (2, 3, 5):
The inclusion exclusion principle would state that the sum of multiples would be:
S(2) + S(3) + S(5) - S(6) - S(10) - S(15) + S(30)
where S(n) is the sum of all multiples of n below the maximum number

Time Complexity:
O(k * 2 ** k), where k is the number of multiples, as there are 2 ** k - 1 non-empty subsets, and calculating the LCM of
each subset takes up to O(k) operations
Each individual sum is calculated in O(1) time as the Gauss Summation Formula runs in constant time no matter the input
This makes it faster overall

Space Complexity:
O(k) as the unique multiples and current combination require up to O(k) storage
"""

from itertools import combinations
from math import lcm


MAX_NUM = 1_000
MULTIPLES = (3, 5)


def sum_of_multiples(multiple: int, limit: int) -> int:
    max_term = (limit - 1) // multiple

    return multiple * max_term * (max_term + 1) // 2

def sum_of_union_of_multiples(multiples: tuple[int, ...], limit: int) -> int:
    if any(multiple <= 0 for multiple in multiples):
        raise ValueError("Multiples must be positive integers.")

    multiples = tuple(set(multiples))
    total = 0

    for size in range(1, len(multiples) + 1):
        sign = 1 if size % 2 == 1 else -1

        for subset in combinations(multiples, size):
            common_multiple = lcm(*subset)
            total += sign * sum_of_multiples(common_multiple, limit)

    return total


def main() -> None:
    print(sum_of_union_of_multiples(MULTIPLES, MAX_NUM))


if __name__ == "__main__":
    main()
