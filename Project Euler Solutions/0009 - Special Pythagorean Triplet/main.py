SUM = 1_000

def main() -> None:
    for a in range(1, SUM - 1):
        for b in range(a + 1, SUM):
            c = SUM - a - b
            
            if a ** 2 + b ** 2 == c ** 2:
                print(a * b * c)

if __name__ == "__main__":
    main()
