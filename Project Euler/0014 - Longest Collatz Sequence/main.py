def find_collatz_length(num: int) -> int:
    length = 1

    while True:
        if num == 1:
            return length

        if num % 2 == 0:
            num /= 2
        else:
            num *= 3
            num += 1

        length += 1


def main() -> None:
    lengths: dict[int, int] = {}

    for i in range(1, 1_000_001):
        lengths[i] = find_collatz_length(i)

    print(list(lengths.keys())[list(lengths.values()).index(max(lengths.values()))])


if __name__ == '__main__':
    main()
