def factorial(num: int) -> int:
    if num <= 1:
        return 1

    return num * factorial(num - 1)


def main() -> None:
    digits = [int(digit) for digit in str(factorial(100))]
    print(sum(digits))


if __name__ == '__main__':
    main()
