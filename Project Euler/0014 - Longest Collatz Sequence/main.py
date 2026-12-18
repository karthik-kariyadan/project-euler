from functools import cache

MAX_NUM = 1_000_000


@cache
def find_collatz_length(num: int, length: int = 1) -> int:
    if num in [1, 2, 4]:
        return length

    if num % 2 == 0:
        return find_collatz_length(num // 2, length + 1)
    else:
        return find_collatz_length(3 * num + 1, length + 1)


def main() -> None:
    max_starting_num = 1
    max_length = find_collatz_length(max_starting_num)

    for num in range(1, MAX_NUM):
        length = find_collatz_length(num)

        if length > max_length:
            max_length = length
            max_starting_num = num

    print(max_starting_num)


if __name__ == "__main__":
    main()
