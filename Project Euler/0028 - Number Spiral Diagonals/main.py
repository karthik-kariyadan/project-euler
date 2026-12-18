SQUARE_SIDE_LENGTH = 1001


def main() -> None:
    num = 1
    diagonals: list[int] = [num]

    for step in range(2, 2 * (SQUARE_SIDE_LENGTH // 2) + 2, 2):
        for i in range(4):
            num += step
            diagonals.append(num)

    print(sum(diagonals))


if __name__ == "__main__":
    main()
