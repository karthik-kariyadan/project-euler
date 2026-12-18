from functools import cache

MAX_NUM = 4_000_000


@cache
def fibonacci(num: int) -> int:
    if num < 2:
        return 1

    return fibonacci(num - 1) + fibonacci(num - 2)


def main() -> None:
    total = 0
    term = 1

    while True:
        num = fibonacci(term)

        if num < MAX_NUM:
            if num % 2 == 0:
                total += num

            term += 1
        else:
            break

    print(total)


if __name__ == "__main__":
    main()
