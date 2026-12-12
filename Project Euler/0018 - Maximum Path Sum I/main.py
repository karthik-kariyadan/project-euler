def dfs(triangle: list[list[int]], row: int, column: int) -> int:
    if row == len(triangle) - 1:
        return triangle[row][column]

    left = dfs(triangle, row + 1, column)
    right = dfs(triangle, row + 1, column + 1)

    return triangle[row][column] + max(left, right)


def main() -> None:
    with open("data.txt") as data:
        triangle: list[list[int]] = [[int(num) for num in row.split()] for row in data.readlines()]

    print(dfs(triangle, 0, 0))


if __name__ == '__main__':
    main()
