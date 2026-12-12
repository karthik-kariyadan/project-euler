from pandas import DataFrame
from numpy import diag, fliplr


def main() -> None:
    with open("data.txt") as data:
        grid = DataFrame([[int(num) for num in line.split()] for line in data.readlines()])

    products: list[int] = []

    for row in grid.itertuples():
        row_list = row

        for i in range(len(row_list) - 3):
            products.append(row_list[i] * row_list[i + 1] * row_list[i + 2] * row_list[i + 3])

    for column in grid.items():
        column_list = column[1].to_list()

        for i in range(len(column_list) - 3):
            products.append(column_list[i] * column_list[i + 1] * column_list[i + 2] * column_list[i + 3])

    for row in range(17):
        for column in range(17):
            diagonal = diag(grid.iloc[row:row + 4, column: column + 4])

            products.append(int(diagonal[0] * diagonal[1] * diagonal[2] * diagonal[3]))

    for row in range(3, 20):
        for column in range(19, 2, -1):
            diagonal = diag(fliplr(grid.iloc[row - 3:row + 1, column - 3:column + 1]))

            products.append(int(diagonal[0] * diagonal[1] * diagonal[2] * diagonal[3]))

    print(max(products))


if __name__ == '__main__':
    main()
