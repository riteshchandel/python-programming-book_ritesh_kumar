import timeit

roll_list = list(range(100_000))
roll_set = set(roll_list)

t_list = timeit.timeit(lambda: 99_999 in roll_list, number=1_000)
t_set = timeit.timeit(lambda: 99_999 in roll_set, number=1_000)
print(f"list: {t_list * 1000:8.2f} ms for 1000 searches")
print(f"set : {t_set * 1000:8.2f} ms for 1000 searches")
print(f"set is about {t_list / t_set:,.0f} times faster here")
