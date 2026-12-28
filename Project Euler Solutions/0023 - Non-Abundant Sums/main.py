from math import isqrt

SMALLEST_ABUNDANT_NUM = 12
SMALLEST_ABUNDANT_SUM = 24
LARGEST_NON_ABUNDANT_SUM = 28_123


def is_abundant(num: int) -> bool:
    if num < SMALLEST_ABUNDANT_NUM:
        return False

    factor_sum = 1

    for factor in range(2, isqrt(num) + 1):
        if num % factor == 0:
            factor_sum += factor

            if factor != num // factor:
                factor_sum += num // factor

    return factor_sum > num


def get_abundant_sums(abundant_nums: list[int]) -> set[int]:
    abundant_sums = set()

    for i, first in enumerate(abundant_nums):
        for second in abundant_nums[i:]:
            total = first + second

            if total > LARGEST_NON_ABUNDANT_SUM:
                break

            abundant_sums.add(total)

    return abundant_sums


def main() -> None:
    abundant_nums: list[int] = [
        num for num in range(SMALLEST_ABUNDANT_NUM, LARGEST_NON_ABUNDANT_SUM + 1) if is_abundant(num)
    ]
    abundant_sums: set[int] = get_abundant_sums(abundant_nums)

    total_non_abundant_sums = 0

    for num in range(1, LARGEST_NON_ABUNDANT_SUM + 1):
        if num not in abundant_sums:
            total_non_abundant_sums += num

    print(total_non_abundant_sums)


if __name__ == "__main__":
    main()
