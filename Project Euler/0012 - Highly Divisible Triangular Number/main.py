from math import floor, sqrt


def find_divisors(num: int) -> list[int]:
    divisors = []

    for i in range(1, floor(sqrt(num)) + 1):
        if num % i == 0:
            divisors.append(i)

            if i != num / i:
                divisors.append(int(num / i))

    return sorted(divisors)


def main() -> None:
    num = 1
    count = 1

    while True:
        if len(find_divisors(num)) <= 500:
            count += 1
            num += count
        else:
            break

    print(num)


if __name__ == '__main__':
    main()
