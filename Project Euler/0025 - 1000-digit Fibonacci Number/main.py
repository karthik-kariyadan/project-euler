from functools import cache

MIN_DIGITS = 1_000


@cache
def fibonacci(num: int) -> int:
    if num <= 2:
        return 1

    return fibonacci(num - 1) + fibonacci(num - 2)


def main() -> None:
    num = 1

    while True:
        if len(str(fibonacci(num))) >= MIN_DIGITS:
            print(num)
            break

        num += 1


if __name__ == "__main__":
    main()
