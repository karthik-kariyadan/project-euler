from math import isqrt

MAX_NUM = 10_000


def find_proper_factors(num: int) -> list[int]:
    proper_factors: list[int] = []

    for i in range(1, isqrt(num) + 1):
        if num % i == 0:
            proper_factors.append(i)

            if num // i not in [num, i]:
                proper_factors.append(num // i)

    return proper_factors


def main() -> None:
    amicable_numbers: set[int] = set()

    for num in range(2, MAX_NUM):
        amicable_num = sum(find_proper_factors(num))

        if sum(find_proper_factors(amicable_num)) == num and amicable_num != num:
            amicable_numbers.update({num, amicable_num})

    print(sum(amicable_numbers))


if __name__ == "__main__":
    main()
