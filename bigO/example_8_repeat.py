def process(words):

    # Часть 1
    for word in words:
        sorted_word = ''.join(sorted(word))
        print(sorted_word)

    # Часть 2
    words.sort()

    # Часть 3
    for word in words:
        print(word)


if __name__ == "__main__":
    a = "a number of strings in a array"
    s = "a length of the most length string in a array"

    words = [
        "cab",
        "dog",
        "ba"
    ]

    process(words)

    # part_1:
    #     O = a * s * log s
    #
    # part_2:
    #     O = s * a * log a
    #
    # part_3:
    #     O = a * s * log s + s * a * log a
    #     O = a * s * (log s + log a)