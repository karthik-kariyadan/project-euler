from math import isqrt

NUM = 600851475143


def main() -> None:
    factors = []
    factored_num = NUM

    for i in range(1, isqrt(NUM)):
        if factored_num % i == 0:
            factored_num /= i
            factors.append(i)

    print(max(factors))


if __name__ == "__main__":
    main()
