from math import gcd

MIN_NUM = 10
MAX_NUM = 100


def main() -> None:
    product_numerator = 1
    product_denominator = 1

    for numerator in range(MIN_NUM, MAX_NUM - 1):
        for denominator in range(numerator + 1, MAX_NUM):
            for digit in set(str(numerator)):
                if digit in str(denominator) and int(digit) != 0:
                    new_numerator = int(str(numerator).replace(digit, "", 1))
                    new_denominator = int(str(denominator).replace(digit, "", 1))

                    if new_numerator * denominator == numerator * new_denominator:
                        product_numerator *= new_numerator
                        product_denominator *= new_denominator

    print(product_denominator // gcd(product_numerator, product_denominator))


if __name__ == "__main__":
    main()
