scores = [38, 72, 49, 91, 56]

labels = ["Pass" if score >= 50 else "Fail" for score in scores]
passed = [score for score in scores if score >= 50]

print(labels, len(labels))       # one output per item
print(passed, len(passed))       # only items that pass the filter
