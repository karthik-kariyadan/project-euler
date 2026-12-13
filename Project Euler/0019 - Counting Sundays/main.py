from datetime import datetime, timedelta

START_DATE = datetime(1901, 1, 1)
END_DATE = datetime(2000, 12, 31)


def main() -> None:
    count = 0

    for year in range(START_DATE.year, END_DATE.year + 1):
        for month in range(1, 13):
            if datetime(year, month, 1).weekday() == 6:
                count += 1

    print(count)


if __name__ == "__main__":
    main()
