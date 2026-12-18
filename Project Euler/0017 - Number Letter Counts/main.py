from num2words import num2words

MAX_NUM = 1_000


def main() -> None:
    print(sum([len(num2words(i).replace(" ", "").replace("-", "")) for i in range(1, MAX_NUM + 1)]))


if __name__ == "__main__":
    main()
