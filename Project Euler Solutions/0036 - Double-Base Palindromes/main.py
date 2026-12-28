MAX_NUM = 1_000_000


def is_palindrome(num: int) -> bool:
    return num == int(str(num)[::-1])


def main() -> None:
    palindromic_sum = 0

    for num in range(MAX_NUM):
        if is_palindrome(num) == is_palindrome(int(bin(num).replace("0b", ""))) == True:
            palindromic_sum += num

    print(palindromic_sum)


if __name__ == "__main__":
    main()
