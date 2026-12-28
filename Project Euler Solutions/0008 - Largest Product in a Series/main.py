from math import prod

ADJACENT_DIGIT_LENGTH = 13


def main() -> None:
    with open("data.txt") as data:
        nums: list[int] = [int(num) for num in list(data.read())]

    max_product = 0

    for i in range(1000 - ADJACENT_DIGIT_LENGTH):
        product = prod(nums[i:i + ADJACENT_DIGIT_LENGTH])
        
        if product > max_product:
            max_product = product

    print(max_product)


if __name__ == "__main__":
    main()
