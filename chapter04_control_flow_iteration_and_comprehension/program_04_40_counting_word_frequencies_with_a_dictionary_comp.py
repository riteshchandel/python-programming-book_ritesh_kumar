text = """Python is easy to learn. Python is also powerful,
and easy code is easy to maintain."""

words = [w.strip(".,").lower() for w in text.split()]
frequency = {word: words.count(word) for word in set(words)}
ranked = sorted(frequency.items(), key=lambda kv: (-kv[1], kv[0]))
top = ranked[:4]
print(top)
