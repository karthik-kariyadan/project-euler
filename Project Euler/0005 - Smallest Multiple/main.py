def is_divisible(num: int) -> bool:
    for i in range(1, 21):
        if num % i != 0:
            return False

    return True


def main() -> None:
    num = 1

    while True:
        if is_divisible(num):
            print(num)
            break
        else:
            num += 1


if __name__ == '__main__':
    main()
