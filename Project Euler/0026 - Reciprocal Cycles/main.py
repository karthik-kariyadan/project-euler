MAX_RECIRPOCAL = 1_000

def get_cycle_length(n: int) -> int:
    if n == 0:
        return 0

    num_to_divide = 10
    remainder = num_to_divide % n
    remainders: list[int] = [remainder]

    while True:
        if remainder == 0:
            return 0

        num_to_divide = remainder * 10
        remainder = num_to_divide % n

        if remainder in remainders:
            return len(remainders)

        remainders.append(remainder)


def main() -> None:
    max_num = 0

    for num in range(MAX_RECIRPOCAL):
        if get_cycle_length(num) > get_cycle_length(max_num):
            max_num = num

    print(max_num)


if __name__ == "__main__":
    main()
