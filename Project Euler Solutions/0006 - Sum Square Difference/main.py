MAX_NUM = 100


def main() -> None:
    print((sum(i for i in range(1, MAX_NUM + 1))) ** 2 - sum(i ** 2 for i in range(1, MAX_NUM + 1)))


if __name__ == "__main__":
    main()
