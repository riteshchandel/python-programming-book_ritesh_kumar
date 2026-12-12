expressions = ["7 + 3 * 4", "(7 + 3) * 4", "40 / 5 / 2",
               "2 ** 2 ** 3", "not 4 > 2",
               "True or False and False", "5 < 8 < 12"]
for text in expressions:
    print(f"{text:26} -> {eval(text)}")
