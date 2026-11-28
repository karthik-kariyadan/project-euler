def main() -> None:
    for i in range(1000):
        for j in range(1000):
            for k in range(1000):
                if (i + j + k == 1000) and (i ** 2 + j ** 2 == k ** 2) and (i < j < k):
                    print(i * j * k)


if __name__ == '__main__':
    main()
