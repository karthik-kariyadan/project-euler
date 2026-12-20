from math import factorial

DIGIT_FACTORIALS: list[int] = [factorial(digit) for digit in range(10)]

MIN_NUM = 10
MAX_NUM = 7 * DIGIT_FACTORIALS[9]


def main() -> None:
    total_curious_number = 0

    for num in range(MIN_NUM, MAX_NUM):
        if sum(DIGIT_FACTORIALS[int(digit)] for digit in str(num)) == num:
            total_curious_number += num

    print(total_curious_number)


if __name__ == "__main__":
    main()
