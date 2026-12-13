from num2words import num2words


def main() -> None:
    print(sum([len(num2words(i).replace(" ", "").replace("-", "")) for i in range(1, 1_001)]))


if __name__ == "__main__":
    main()
