students = [("Asha", 82), ("Ravi", 76), ("Neha", 91),
            ("Kabir", 82), ("Ishaan", 68)]

by_marks = sorted(students, key=lambda s: s[1])
print([name for name, _ in by_marks])
top_first = sorted(students, key=lambda s: s[1], reverse=True)
print([name for name, _ in top_first])

# Leaderboard: highest marks first, ties broken alphabetically
board = sorted(students, key=lambda s: (-s[1], s[0]))
for rank, (name, marks) in enumerate(board, start=1):
    print(rank, name, marks)

products = [{"name": "Pen", "price": 10},
            {"name": "Notebook", "price": 45},
            {"name": "Folder", "price": 25}]
print(min(products, key=lambda p: p["price"]))
print(max(products, key=lambda p: p["price"])["name"])

words = ["banana", "apple", "Fig", "cherry"]
print(sorted(words))                       # capitals first
print(sorted(words, key=str.lower))        # an existing function
print(sorted(words, key=len))
