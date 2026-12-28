from itertools import permutations
from string import digits

PERMUTATION_INDEX = 1_000_000


def main() -> None:
    digit_permutations: list[tuple[str]] = list(permutations(list(digits)))
    lexicographic_permutations: list[str] = ["".join(digit_permutation) for digit_permutation in digit_permutations]

    print(lexicographic_permutations[PERMUTATION_INDEX - 1])


if __name__ == "__main__":
    main()
