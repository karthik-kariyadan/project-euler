from math import isqrt

MAX_NUM = 2_000_000


def is_prime(num: int) -> bool:
    for i in range(2, isqrt(num) + 1):
        if num % i == 0:
            return False

    return True


def main() -> None:
    print(sum(num for num in range(2, MAX_NUM) if is_prime(num)))


if __name__ == "__main__":
    main()
