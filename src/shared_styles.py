def title_case(my_string):
    new_string = []

    lowercase_words = {"a",
                        "an",
                        "the",
                        "and",
                        "as",
                        "but",
                        "for",
                        "if",
                        "nor",
                        "or",
                        "so",
                        "yet",
                        "at",
                        "by",
                        "in",
                        "of",
                        "on",
                        "per",
                        "to",
                        "up",
                        "via"}

    separate_words = my_string.lower().split()

    for i, word in enumerate(separate_words):
        if i == 0 or word not in lowercase_words:
            new_string.append(word.capitalize())
        else:
            new_string.append(word)

    return " ".join(new_string)


# testing
print(title_case("why sleep is essential for memory"))
print(type(title_case("why sleep is essential for memory")))