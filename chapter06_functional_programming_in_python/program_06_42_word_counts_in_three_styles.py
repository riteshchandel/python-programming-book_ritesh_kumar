from collections import Counter
from functools import reduce

text = """the quick brown fox jumps over the lazy dog the dog
sleeps and the fox runs"""

# Imperative: update a dictionary in a loop
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(sorted(counts.items(), key=lambda kv: -kv[1])[:3])

# Functional: fold the words into a new dictionary
def add_word(acc, word):
    return {**acc, word: acc.get(word, 0) + 1}
counts_f = reduce(add_word, text.split(), {})
print(counts_f == counts)

# Library: Counter does the counting for us
print(Counter(text.split()).most_common(3))
