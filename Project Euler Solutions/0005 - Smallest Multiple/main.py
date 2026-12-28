from math import lcm

MAX_NUM = 20

def main() -> None:
    print(lcm(*range(1, MAX_NUM + 1)))


if __name__ == "__main__":
    main()
