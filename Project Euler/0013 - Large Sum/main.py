def main() -> None:
    with open("data.txt") as data:
        nums = [int(num.strip()) for num in data.readlines()]

    print(str(sum(nums))[:10])


if __name__ == '__main__':
    main()
