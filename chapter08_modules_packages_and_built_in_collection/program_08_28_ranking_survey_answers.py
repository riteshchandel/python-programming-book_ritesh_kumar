from collections import Counter

votes = ["Python", "Java", "Python", "C++", "Go",
         "Python", "Java", "Go", "C++", "Python"]
tally = Counter(votes)
print(tally.most_common(2))
print(tally.most_common())                 # ties: first seen first
ranking = sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))
print(ranking)                             # ties: alphabetical
