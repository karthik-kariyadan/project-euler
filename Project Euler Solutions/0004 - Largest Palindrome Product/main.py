MIN_NUM = 100
MAX_NUM = 1000

def is_palindrome(num: int) -> bool:
    return str(num) == str(num)[::-1]


def main() -> None:
    max_product = 0
    
    for num1 in range(MIN_NUM, MAX_NUM):
        for num2 in range(MIN_NUM, MAX_NUM):
            if is_palindrome(num1 * num2) and num1 * num2 > max_product:
                max_product = num1 * num2
                
    print(max_product)


if __name__ == "__main__":
    main()
