import keyword

hard = keyword.kwlist
print("Number of hard keywords:", len(hard))
for i in range(0, len(hard), 7):
    print("  ", ", ".join(hard[i:i + 7]))

print("Soft keywords:", keyword.softkwlist)
print(keyword.iskeyword("for"))
print(keyword.issoftkeyword("match"))
