from math import factorial

GRID_LENGTH = 40


def main() -> None:
    print(int(factorial(GRID_LENGTH) / (factorial(GRID_LENGTH // 2) ** 2)))


if __name__ == "__main__":
    main()
