MULTIPLICAND_MULTIPLIER_LENGTHS = [(1, 4), (2, 3)]


def is_pandigital(num: int) -> bool:
    return set(int(digit) for digit in str(num)) == set(range(1, 10)) and len(str(num)) == 9


def main() -> None:
    products: set[int] = set()

    for multiplicand_multiplier_length in MULTIPLICAND_MULTIPLIER_LENGTHS:
        for multiplicand in range(
                10 ** (multiplicand_multiplier_length[0] - 1), 10 ** multiplicand_multiplier_length[0]
        ):
            for multiplier in range(
                    10 ** (multiplicand_multiplier_length[1] - 1), 10 ** multiplicand_multiplier_length[1]
            ):
                product = multiplicand * multiplier

                if is_pandigital(int(f"{multiplicand}{multiplier}{product}")):
                    products.add(product)

    print(sum(products))


if __name__ == "__main__":
    main()
