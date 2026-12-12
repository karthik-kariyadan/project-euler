def main() -> None:
    with open("data.txt") as data:
        num: int = int(data.read())

    products: list[int] = []

    for i in range(987):
        product = 1

        for j in range(13):
            product *= int(str(num)[i + j])

        products.append(product)

    print(max(products))


if __name__ == '__main__':
    main()
