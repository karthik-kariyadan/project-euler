START = 2
END = 100


def main() -> None:
    powers: set[int] = set()

    for a in range(START, END + 1):
        for b in range(START, END + 1):
            powers.add(a ** b)

    print(len(powers))


if __name__ == "__main__":
    main()
