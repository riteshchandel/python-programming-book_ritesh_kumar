scores = [10, 20, 30]
backup = scores          # no copy is made
backup.append(40)
print(scores)
print(scores is backup)
