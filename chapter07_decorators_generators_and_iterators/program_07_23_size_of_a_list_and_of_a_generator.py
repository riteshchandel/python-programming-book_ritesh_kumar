import sys

squares_list = [n * n for n in range(1_000_000)]
squares_gen = (n * n for n in range(1_000_000))
print("list object     :", sys.getsizeof(squares_list), "bytes")
print("generator object:", sys.getsizeof(squares_gen), "bytes")
print(next(squares_gen), next(squares_gen), next(squares_gen))
