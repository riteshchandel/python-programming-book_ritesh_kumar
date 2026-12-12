squares = []
for number in range(1, 6):
    squares.append(number ** 2)
print(squares)

squares = [number ** 2 for number in range(1, 6)]
print(squares)

celsius = [0, 10, 20, 30]
print([(value * 9 / 5) + 32 for value in celsius])

values = [3, 8, 11, 14, 17, 20]
print([value for value in values if value % 2 == 0])

names = [" Asha ", "RAVI ", " Meera"]
print([name.strip().title() for name in names])
