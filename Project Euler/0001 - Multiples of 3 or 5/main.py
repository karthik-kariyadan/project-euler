MAX_NUM = 1_000

def main() -> None:
    print(sum(num for num in range(MAX_NUM) if num % 3 == 0 or num % 5 == 0))


if __name__ == "__main__":
    main()
