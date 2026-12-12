# A name saved as UTF-8 but opened as Latin-1 (Windows-1252 style)
original = "Café Müller"
stored = original.encode("utf-8")

wrong = stored.decode("latin-1")
right = stored.decode("utf-8")
print("Wrong codec :", wrong)
print("Right codec :", right)
