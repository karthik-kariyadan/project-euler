from math import sqrt, floor


def main() -> None:
    num = 600851475143
    factors = []

    for i in range(1, floor(sqrt(num))):
        if num % i == 0:
            num /= i
            factors.append(i)

    print(max(factors))


if __name__ == '__main__':
    main()
