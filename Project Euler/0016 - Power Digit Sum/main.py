POWER = 1_000


def main() -> None:
    print(sum([int(digit) for digit in str(2 ** POWER)]))


if __name__ == "__main__":
    main()
