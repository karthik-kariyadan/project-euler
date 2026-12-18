from math import isqrt

NUM_OF_DIVISORS = 500


def find_divisors(num: int) -> list[int]:
    divisors: list[int] = []

    for i in range(1, isqrt(num) + 1):
        if num % i == 0:
            divisors.append(i)

            if i != num / i:
                divisors.append(int(num // i))

    return divisors


def main() -> None:
    num = 1
    iteration = 1

    while True:
        if len(find_divisors(num)) <= NUM_OF_DIVISORS:
            iteration += 1
            num += iteration
        else:
            break

    print(num)


if __name__ == "__main__":
    main()
