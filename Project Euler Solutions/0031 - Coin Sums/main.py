COIN_SUM = 200
COINS = [1, 2, 5, 10, 20, 50, 100, 200]


def main() -> None:
    num_of_ways: list[int] = [1] + [0] * 200

    for coin in COINS:
        for amount in range(coin, COIN_SUM + 1):
            num_of_ways[amount] += num_of_ways[amount - coin]

    print(num_of_ways[COIN_SUM])


if __name__ == "__main__":
    main()
