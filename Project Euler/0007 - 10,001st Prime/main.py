from math import floor, sqrt


def is_prime(num: int) -> bool:
    for i in range(2, floor(sqrt(num)) + 1):
        if num % i == 0:
            return False

    return True


def main() -> None:
    prime = 0
    num = 2

    while True:
        if is_prime(num):
            prime += 1

        if prime == 10_001:
            print(num)
            break

        num += 1


if __name__ == '__main__':
    main()
