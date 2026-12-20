POWER = 5
MAX_NUM_LENGTH = 6


def main() -> None:
    min_num = 2
    max_num = MAX_NUM_LENGTH * 9 ** 5
    total = 0

    for num in range(min_num, max_num + 1):
        digit_sum: int = sum(int(digit) ** 5 for digit in str(num))

        if digit_sum == num:
            total += num

    print(total)


if __name__ == "__main__":
    main()
