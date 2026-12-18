from math import isqrt, prod

A_MIN = -999
A_MAX = 999
B_MIN = -1_000
B_MAX = 1_000


def is_prime(num: int) -> bool:
    if num < 2:
        return False

    for factor in range(2, isqrt(num) + 1):
        if num % factor == 0:
            return False

    return True


def get_number_of_primes(a: int, b: int) -> int:
    def equation(n) -> int:
        return (n ** 2) + (a * n) + b

    num = 0

    while True:
        if not is_prime(equation(num)):
            return num

        num += 1


def main() -> None:
    max_primes = 0
    max_coefficients = (0, 0)

    for a in range(A_MIN, A_MAX + 1):
        for b in range(B_MIN, B_MAX + 1):
            if not is_prime(b):
                continue

            num_primes = get_number_of_primes(a, b)

            if num_primes > max_primes:
                max_primes = num_primes
                max_coefficients = (a, b)

    print(prod(max_coefficients))


if __name__ == "__main__":
    main()
