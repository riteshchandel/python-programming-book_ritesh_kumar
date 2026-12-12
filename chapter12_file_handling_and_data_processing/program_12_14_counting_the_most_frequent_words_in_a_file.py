from collections import Counter
import string

STOP = {"the", "of", "on", "will", "be", "and", "their", "is", "to",
        "not", "must", "without"}
words = Counter()
with open("notice.txt", encoding="utf-8") as f:
    for line in f:
        for w in line.lower().split():
            w = w.strip(string.punctuation)
            if w and w not in STOP:
                words[w] += 1
print("distinct words:", len(words), "| total:", sum(words.values()))
for word, n in words.most_common(5):
    print(f"{word:14}{n}")
