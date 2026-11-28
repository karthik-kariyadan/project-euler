from math import floor, sqrt


def is_prime(num: int) -> bool:
    for i in range(2, floor(sqrt(num)) + 1):
        if num % i == 0:
            return False

    return True


def main() -> None:
    total = 0
    num = 2

    while True:
        if num < 2_000_000:
            total += num
        else:
            break

        num += 1

        while not is_prime(num):
            num += 1

    print(total)


if __name__ == '__main__':
    main()
