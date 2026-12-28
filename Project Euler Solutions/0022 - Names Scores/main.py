def get_position_in_alphabet(char: str) -> int:
    return ord(char) - ord("A") + 1


def get_name_score(name: str, index: int) -> int:
    return sum(get_position_in_alphabet(char) for char in name) * index


def main() -> None:
    with open("names.txt") as names_file:
        names = sorted(list(name.strip('"') for name in names_file.read().split(",")))

    print(sum(get_name_score(name, i + 1) for i, name in enumerate(names)))


if __name__ == "__main__":
    main()
