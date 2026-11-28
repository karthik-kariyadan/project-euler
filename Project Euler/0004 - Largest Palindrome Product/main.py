def is_palindrome(num: int) -> bool:
    return str(num) == str(num)[::-1]


def main() -> None:
    palindromic_products: dict[tuple[int, int], int] = {}
    a, b = 100, 100

    for _ in range(900):
        for _ in range(900):
            if is_palindrome(a * b):
                palindromic_products[(a, b)] = a * b

            b += 1

        b = 100
        a += 1

    print(max(palindromic_products.values()))


if __name__ == '__main__':
    main()
