from math import isqrt

PRIME_INDEX = 10_001


def is_prime(num: int) -> bool:
    for i in range(2, isqrt(num) + 1):
        if num % i == 0:
            return False

    return True


def main() -> None:
    prime = 0
    num = 2

    while True:
        if is_prime(num):
            prime += 1

        if prime == PRIME_INDEX:
            print(num)
            break

        num += 1


if __name__ == "__main__":
    main()
