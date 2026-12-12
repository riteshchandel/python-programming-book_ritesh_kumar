def recursive_sum(values, index=0):
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)

def reverse_text(text):
    if len(text) <= 1:
        return text
    return reverse_text(text[1:]) + text[0]

def is_palindrome(word):
    word = word.lower()
    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])

print(recursive_sum([2, 4, 6, 8]))
print(reverse_text("PYTHON"))
for w in ("Malayalam", "Level", "Python"):
    print(w, is_palindrome(w))
