from math import isqrt

MAX_NUM = 1_000_000


def is_prime(num: int) -> bool:
    if num < 2:
        return False

    for factor in range(2, isqrt(num) + 1):
        if num % factor == 0:
            return False

    return True


def main() -> None:
    primes = [num for num in range(MAX_NUM) if is_prime(num)]
    circular_prime_num = 0

    for prime in primes:
        valid = True

        for i in range(1, len(str(prime))):
            new_num = int(str(prime)[i:] + str(prime)[:i])

            if not is_prime(new_num):
                valid = False
                break

        if valid:
            circular_prime_num += 1

    print(circular_prime_num)


if __name__ == "__main__":
    main()
