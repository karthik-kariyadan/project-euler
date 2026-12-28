from math import factorial

FACTORIAL = 100


def main() -> None:
    print(sum(int(digit) for digit in str(factorial(FACTORIAL))))


if __name__ == "__main__":
    main()
