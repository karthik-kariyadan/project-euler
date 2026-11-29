# from num2words import num2words

KNOWN_VALUES = {
    "one": 3,
    "two": 3,
    "three": 5,
    "four": 4,
    "five": 4,
    "six": 3,
    "seven": 5,
    "eight": 5,
    "nine": 4,
    "ten": 3,
    "eleven": 6,
    "twelve": 6,
    "thirteen": 8,
    "fourteen": 8,
    "fifteen": 7,
    "sixteen": 7,
    "seventeen": 9,
    "eighteen": 8,
    "nineteen": 8,
    "twenty": 6,
    "thirty": 6,
    "forty": 5,
    "fifty": 5,
    "sixty": 5,
    "seventy": 7,
    "eighty": 6,
    "ninety": 6,
    "hundred": 7,
    "thousand": 8,
    "and": 3
}


def main() -> None:
    total = 0

    one_to_nine = sum(
        KNOWN_VALUES[word] for word in ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    )
    ten_to_twenty = sum(KNOWN_VALUES[word] for word in
                        ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
                         "eighteen", "nineteen", "twenty"])
    twenty_one_to_ninety_nine = (
            9 * KNOWN_VALUES["twenty"] +
            10 * sum(KNOWN_VALUES[word] for word in
                     ["thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]) +
            8 * one_to_nine
    )
    one_to_ninety_nine = one_to_nine + ten_to_twenty + twenty_one_to_ninety_nine
    one_hundred_to_nine_hundred_and_ninety_nine = 100 * one_to_nine + 900 * KNOWN_VALUES["hundred"] + \
                                                  9 * one_to_ninety_nine + 9 * 99 * KNOWN_VALUES["and"]
    one_to_one_thousand = one_to_ninety_nine + one_hundred_to_nine_hundred_and_ninety_nine + KNOWN_VALUES["one"] + \
                          KNOWN_VALUES["thousand"]

    print(one_to_one_thousand)

    # print(sum([len(num2words(i).replace(" ", "").replace("-", "")) for i in range(1, 1_001)]))


if __name__ == '__main__':
    main()
